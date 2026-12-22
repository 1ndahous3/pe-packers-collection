"""Run a fixture in a Windows job with one process and bounded cleanup.

The child starts suspended, joins the job, then resumes. The one-process limit
rejects recursive host relaunches; closing the job kills any remaining member.
This is process containment for benign fixtures, not a security sandbox.
Use running(command, **Popen_kwargs) as a context manager, or run() like
subprocess.run() with explicit stdout/stderr and timeout arguments.
Successful checks also require a readable Windows Application log and no
Application Error 1000 matching the launched PID and creation time.
"""
from contextlib import contextmanager
import ctypes as c
from ctypes import wintypes as w
import os
from pathlib import Path
import subprocess
import time
import xml.etree.ElementTree as ET

k = c.WinDLL('kernel32', use_last_error=True)
n = c.WinDLL('ntdll')
class BasicLimits(c.Structure):
    _fields_ = [('process_time', c.c_int64), ('job_time', c.c_int64),
                ('flags', w.DWORD), ('min_working_set', c.c_size_t),
                ('max_working_set', c.c_size_t), ('process_limit', w.DWORD),
                ('affinity', c.c_size_t), ('priority', w.DWORD), ('scheduling', w.DWORD)]
class IoCounters(c.Structure):
    _fields_ = [(name, c.c_uint64) for name in ('read_ops','write_ops','other_ops','read_bytes','write_bytes','other_bytes')]
class Limits(c.Structure):
    _fields_ = [('basic', BasicLimits), ('io', IoCounters),
                ('process_memory', c.c_size_t), ('job_memory', c.c_size_t),
                ('peak_process_memory', c.c_size_t), ('peak_job_memory', c.c_size_t)]
for name, args, result in (
    ('CreateJobObjectW', [c.c_void_p,w.LPCWSTR],w.HANDLE),
    ('SetInformationJobObject',[w.HANDLE,c.c_int,c.c_void_p,w.DWORD],w.BOOL),
    ('AssignProcessToJobObject',[w.HANDLE,w.HANDLE],w.BOOL),
    ('CloseHandle',[w.HANDLE],w.BOOL),
    ('GetProcessTimes',[w.HANDLE] + [c.POINTER(w.FILETIME)] * 4,w.BOOL),
    ('SetErrorMode',[w.UINT],w.UINT),
):
    fn=getattr(k,name);fn.argtypes=args;fn.restype=result
n.NtResumeProcess.argtypes=[w.HANDLE]
n.NtResumeProcess.restype=w.LONG


def process_created(process):
    """Get the exact FILETIME used in Application Error / ProcessCreationTime."""
    start, end, kernel, user = (w.FILETIME() for _ in range(4))
    if not k.GetProcessTimes(int(process._handle), c.byref(start), c.byref(end),
                            c.byref(kernel), c.byref(user)):
        raise c.WinError(c.get_last_error())
    return start.dwHighDateTime << 32 | start.dwLowDateTime


def check_events(xml, pid, created):
    """Read the faulting PID in EventData, not the event writer in System."""
    try:
        events = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise ValueError(f'Cannot verify PID {pid}: invalid Windows event XML') from exc
    if events.tag != 'Events':
        raise ValueError(f'Cannot verify PID {pid}: unexpected Windows event response')
    for event in events:
        fields = {node.get('Name'): node.text for node in event.findall('./{*}EventData/{*}Data')}
        try:
            identity = int(fields['ProcessId'], 0), int(fields['ProcessCreationTime'], 0)
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f'Cannot verify PID {pid}: missing event identity') from exc
        if identity != (pid, created):
            continue
        raise ValueError(
            f"Application Error 1000, record {event.findtext('./{*}System/{*}EventRecordID')}: "
            f"{fields.get('AppName')} (PID {pid}), module {fields.get('ModuleName')}, "
            f"exception {fields.get('ExceptionCode')}, offset {fields.get('FaultingOffset')}"
        )


def check_application_errors(pid, created):
    """Reject logged crashes even when the process returned zero and printed OK."""
    # Allow for delivery to the Application log, including a late rundll32 detach.
    time.sleep(0.25)
    # FILETIME counts 100 ns ticks since 1601. Bound the query even on large logs.
    started_ms = created // 10_000 - 11_644_473_600_000
    age_ms = max(0, time.time_ns() // 1_000_000 - started_ms)
    query = ("*[System[Provider[@Name='Application Error'] and EventID=1000 and "
             f"TimeCreated[timediff(@SystemTime) <= {age_ms + 5000}]] and "
             f"EventData[Data[@Name='ProcessId']={pid}]]")
    tool = Path(os.environ['WINDIR']) / 'System32' / 'wevtutil.exe'
    result = subprocess.run(
        [str(tool), 'qe', 'Application', '/q:' + query, '/f:xml', '/e:Events', '/uni:true'],
        stdin=subprocess.DEVNULL, capture_output=True, timeout=5,
        creationflags=subprocess.CREATE_NO_WINDOW)
    if result.returncode:
        reason = result.stderr.decode('utf-16', errors='replace').strip()
        raise ValueError(f'Cannot verify PID {pid}: wevtutil exit {result.returncode}: {reason}')
    check_events(result.stdout, pid, created)


@contextmanager
def running(command, max_processes=1, **kwargs):
    job=k.CreateJobObjectW(None,None)
    if not job:
        raise c.WinError(c.get_last_error())
    process=None
    try:
        limits=Limits()
        limits.basic.flags=0x2008  # KILL_ON_JOB_CLOSE | ACTIVE_PROCESS
        if not 1 <= max_processes <= 16:
            raise ValueError("Invalid process limit.")
        limits.basic.process_limit=max_processes
        if not k.SetInformationJobObject(job,9,c.byref(limits),c.sizeof(limits)):
            raise c.WinError(c.get_last_error())
        kwargs['creationflags']=kwargs.get('creationflags',0)|0x4  # CREATE_SUSPENDED
        old_mode=k.SetErrorMode(0x8003)
        try:
            process=subprocess.Popen(command,**kwargs)
        finally:
            k.SetErrorMode(old_mode)
        if not k.AssignProcessToJobObject(job,int(process._handle)):
            raise c.WinError(c.get_last_error())
        created = process_created(process)
        status=n.NtResumeProcess(int(process._handle))
        if status:
            raise OSError(f'Cannot resume fixture: NTSTATUS {status & 0xffffffff:#x}')
        yield process
    finally:
        k.CloseHandle(job)
        if process is not None:
            if process.poll() is None:
                process.kill()
            process.wait(timeout=5)
    # Do not mask an exception raised by the caller or by job cleanup.
    check_application_errors(process.pid, created)


def run(command, timeout=None, **kwargs):
    with running(command, **kwargs) as process:
        out, err=process.communicate(timeout=timeout)
        return subprocess.CompletedProcess(command,process.returncode,out,err)
