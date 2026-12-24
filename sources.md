# Sources

Public collections, inventories, and research resources used to seed this index:

- [Dataset of Packed PE](https://github.com/packing-box/dataset-packed-pe) — Packed and unpacked PE samples with corrected labels and outliers. Sanitization concerns dataset quality, not a guarantee that samples are harmless.
- [PackingData](https://github.com/chesvectain/PackingData) — Original corpus. Some samples are mislabeled; consult the corrected fork and the FFRI evaluation.
- [Tuts4You UnpackMe Collection (2016)](https://forum.tuts4you.com/files/file/1314-tuts-4-you-unpackme-collection-2016/) — UnpackMe samples covering many packers and versions, primarily PE32 with a smaller PE64 section. Downloads require an account.
- [Packing Box](https://github.com/packing-box/docker-packing-box) — Dataset generation and management tools. Its [packer configuration](https://github.com/packing-box/docker-packing-box/blob/main/src/conf/packers.yml) provides a machine-readable inventory; listed integrations may be incomplete or unavailable.
- [Unipacker samples](https://github.com/unipacker/unipacker/tree/master/Sample) — Fixtures accompanying a Unicorn-based unpacker. Most are real malware, according to the sample README. Sample presence does not imply unpacker support.
- [Packware](https://github.com/ucsb-seclab/packware) — Research data and experiment code, including links between packed samples and originals. Binaries are available by contacting the authors.
- [Awesome Executable Packing](https://github.com/packing-box/awesome-executable-packing) — Directory of packers, unpackers, datasets, and publications.
- [Detect It Easy](https://github.com/horsicq/Detect-It-Easy) — The [PE signature database](https://github.com/horsicq/Detect-It-Easy/tree/0b5454f21eea920a4444ae5d513da969555a221a/db/PE) provides family names, detection logic, version labels, and project references. Detection alone does not prove an exact version or successful unpacking.
- [Corkami PE examples](https://github.com/corkami/pocs/tree/master/PE) — Unusual PE structures for testing loaders, emulators, and reconstruction.
- [FFRI PackerDetectionToolEvaluation](https://github.com/FFRI/PackerDetectionToolEvaluation) — Detector evaluation, PackingData label corrections, and references to [RCE_Lab](https://github.com/apuromafo/RCE_Lab) UnpackMe samples.

Sample contents and availability must be checked when importing a case.

## Managed PE references

- [.NETZ releases](https://github.com/madebits/msnet-netz-compressor/releases) and [MPRESS](https://web.archive.org/web/20150305181805/http://www.matcode.com/mpress.htm) cover compression of .NET Framework executables.
- [Costura.Fody](https://github.com/Fody/Costura) documents embedding dependencies as resources. [LibZ](https://github.com/MiloszKrajewski/LibZ) also supports assembly containers. Both tools have versioned NuGet packages.
- Microsoft's [single-file guide](https://learn.microsoft.com/en-us/dotnet/core/deploying/single-file/overview) describes publish modes. The SDK's [manifest](https://github.com/dotnet/runtime/blob/v10.0.0/src/installer/managed/Microsoft.NET.HostModel/Bundle/Manifest.cs) and [file entry](https://github.com/dotnet/runtime/blob/v10.0.0/src/installer/managed/Microsoft.NET.HostModel/Bundle/FileEntry.cs) define assembly locations and compression metadata.

## Additional catalogs and acquisition leads

The [SAC archiver catalog](https://www.sac.sk/files.php?d=7&l=) preserves standalone distributions including [JDPack](https://www.sac.sk/download/pack/jdpack.zip), [Software Compress](https://www.sac.sk/download/pack/softcomp.zip) and [PECompact](https://www.sac.sk/download/pack/pec2.zip). Verify the release and file format against the bundled manual.

Awesome links to these collections without listing all their contents. They can supply versions, manuals, archive names and unpacking methods absent from its packer entries.

| Source | Useful material and limits |
| --- | --- |
| [Assiste](https://web.archive.org/web/20211017145403/https://assiste.com/Packer.html) | Historical names, authors and versions, including PKLite32. Mixes PE tools with DOS utilities, archivers, unpackers and malware labels; filter by payload and tool identity. |
| [ProTools](https://protools.narod.ru/packers.htm) | Historical product descriptions and download leads. Linked binaries were not verified. |
| [Defacto2 packers](https://web.archive.org/web/20240928172542/https://defacto2.net/f/a520164) and [unpackers](https://web.archive.org/web/20240214181649/https://defacto2.net/f/a218ab4?dosmachine=svga&dosspeed=max&dosutils=true) | Archive member names and documentation; much is DOS-oriented, and the unpacker listing is incomplete. A listing alone does not establish a retrievable PE tool. |
| [PE Compression Test](https://web.archive.org/web/20250427032942/http://pect.atspace.com/) | Versions, packing settings and output sizes. Executable validity was not checked consistently; this is a historical benchmark. |
| [OllyDbg scripts](https://github.com/xshows/ollydbg-script/tree/a6900722c747719ffe312dddd0ad2fa12b8ac97b) | OEP finding, import repair and unpacking references. Scripts were read as text; their applicability remains untested. |
| [EXEInfo-PE](https://github.com/ExeinfoASL/ASL) | Additional identity and version clues. Detector labels alone do not establish an available packing tool. |
| [CRACKL@B SUN DVD 2010](https://archive.org/details/cracklb-2010) ([second image](https://archive.org/details/crackl-b-sun-dvd-2010)) | Historical packer distributions, source packages, unpackers and PE utilities; selected acquisition leads below. |

Concrete search terms retained from the catalogs:

- **WWPack32 full build:** the [Sources.ru archive name](https://forum.sources.ru/index.php?showtopic=128692&view=showall) `WWPack32_1.20_full.rar` led to `ANALYZE_L@B/Packers/WWPack32 1.20 Full.rar` on [CRACKL@B SUN DVD 2010](https://archive.org/details/cracklb-2010). A [second ISO image](https://archive.org/details/crackl-b-sun-dvd-2010) contains the identical RAR. The binary credits Ghosthunter; see the [retained tool and verified fixtures](packers/wwpack32/README.md).
- Defacto2 archive directories: `32lite.02d-Oleg Prokhorov/`, `shrinker.34demo-blink/`.
- ProTools version labels: `Armadillo 1.83`, `CodeCrypt 0.164`, `Crunch 1.0`, `Ding Boy's PE-Lock 1.5b3`, `Fusion 1.0`, `LameCrypt 1.00 alpha`, `NeoLite 2.0`, `NFO 1.0`, `PCPEC alpha preview`, `PE Diminisher 0.1`, `PE password protector by SMT`, `PE-PROTECT 0.9 beta`, `PE-PaCK 1.0`, `PE-SHiELD 0.25`, `PECRYPT32 1.02`, `PELOCKnt 2.04`, `PKLite32 1.1`, `Shrinker 3.4`, `PE-Encrypter 2.0 by Stone`, `tElock 0.41c`, `VGCrypt 0.75`.
- PE Compression Test version labels: `bambam 0.01`, `exe32pack 1.38 / 1.42`, `ezip 1.0`, `JDPack 1.01`, `PCShrink 0.71`, `PE Quake 0.0.6`, `PolyEnE 0.01+`, `Thunderbolt 0.02`.

The [Packing Box configuration reviewed](https://github.com/packing-box/docker-packing-box/blob/91fd2865d3bcd620131ab126e906eb5a52c0ed67/src/conf/packers.yml) supplies installation and packing recipes for FSG, MEW, RLPack and tElock. Its integration results are upstream claims; its AinEXE description says DOS while the format field says PE32. ThinApp's documented build workflow also does not reproduce a legacy Thinstall stub automatically.

The [EXETOOLS Win32 compressor catalog](https://web.archive.org/web/*/http://www.exetools.com/files/compressors/win/*) includes early [ASPack](packers/aspack/internals.md), [PECompact](packers/pecompact/internals.md) and [Petite](packers/petite/README.md) distributions. Check the program banner against the package documentation. Archive names can be misleading.

## CRACKL@B SUN DVD 2010

The disc README identifies **SUN** as the programming/reversing collection and **SKY** as general-purpose software. Start with `ANALYZE_L@B/`; its category-level `folder.txt` files describe the archives.

| Location | Useful acquisition leads |
| --- | --- |
| `Packers/` | NeoLite 2.0, PKLITE32 1.1, CodeCrypt 0.16, DBPE 1.5, [EZip 1.0](packers/ezip/) (matches the author ZIP), PCPEC, PE Diminisher 0.1; additional editions/versions include RLPack Full 1.21, NsPack 3.7, MoleBox Pro 2.6.1, PECompact 2.79d and 3.00.2. |
| `Packers/` source packages | dePACK contains a Delphi project; LameCrypt 1.00, QuickPack 0.1 and SimplePack 1.3 Final contain assembly sources and packer executables. Archive contents were inspected; builds were not tested. |
| `Protectors/` | [tElock 0.98](packers/telock/), [PeX 0.99](packers/pex/), PESpin 1.304, yC 1.3, yP 1.02; also ASProtect, Armadillo, Obsidium, Themida and VMProtect distributions. |
| `Unpackers/`, `EXE Tools/`, `Debuggers/` | QuickUnpack 2.1, QuickUnpack DLL 1.2, ap0x Unpackers Pack + SDK, ReloX 1.0, TLS Analyser with source, LordPE, PE Tools, OllyScript BIG Collection and OllyDbg plugins. |

The source in `ANALYZE_L@B/Packers/QuickPack 0.1.rar` identifies the tool as QuickPack NT 0.1 alpha. The archive contains `qpack.asm` and `qpack.exe`. The same DVD directory includes the dePack Delphi project, the Simple Pack 1.3 Final assembly project and PCPEC with its WinHelp manual. [SUN DVD](https://archive.org/details/cracklb-2010)

The MSLRH 0.31 changelog in `ANALYZE_L@B/Protectors/MSLRHv0.31.rar` documents code encryption and signature spoofing. PEiD lists a 0.32a variant that imitates NeoLite. [SUN DVD](https://archive.org/details/cracklb-2010) · [PEiD entry](https://github.com/packing-box/peid/blob/2ade4abe6434b0dc884009034c54955eb0177700/src/peid/db/userdb.txt#L7526)

DVD additions for existing families are recorded in [ASPack](packers/aspack/README.md), [PECompact](packers/pecompact/README.md), [NSPack](packers/nspack/README.md), [MEW](packers/mew/README.md), [Packman](packers/packman/README.md), [RLPack](packers/rlpack/README.md), [PESpin](packers/pespin/README.md) and [WWPack32](packers/wwpack32/README.md). Other distributions above remain acquisition leads. Version/edition labels are acquisition leads; verify tool identity before changing the index. PKLITE 1.50 is distinct from PKLITE32.

The DVD binaries for FSG 2.0, MEW 11 SE 1.2 and PE-PaCK 1.0 match the retained tools. Despite its 0.39 archive name, the UPack package contains the existing 0.399 CLI and 0.39final English GUI. Language variants and UPX frontends/scramblers do not add a new packer version. Use the official downloads for [UPX 1.25 and 3.04](packers/upx/README.md#versions-and-fixtures) and [Petite 2.2](packers/petite/README.md#versions-and-fixtures); these versions do not require DVD recovery. [NeoLite 2.0 trial](packers/neolite/README.md) is also available directly from SAC and Infania as identical `neolte20.zip` distributions; its tools were obtained there without using the DVD. The same applies to [PKLITE32 1.1 shareware](packers/pklite32/README.md): both mirrors supply identical `pkl3211.exe` distributions.

Use [Internet Archive metadata](https://archive.org/metadata/cracklb-2010) to locate `SUN_2010.iso`. Its ISO9660/Joliet directory provides each archive's extent; HTTP Range requests can retrieve individual files without downloading the entire DVD. Resolve extents separately for each image: the two images differ, although their WWPack32 RARs are byte-identical.

[GBPPR's collection directory](https://www.gbppr.net/proj.html) also names related CRACKL@B, RCE tool library and Tuts4You collections for future searches.

### Public alternatives for retained DVD versions

A matching version label is not enough to replace a distribution: compare the tool and required dependencies, including the edition and third-party modifications.

| Version | Public-source review and archive decision |
| --- | --- |
| Petite 2.2 | [Official ZIP](https://www.un4seen.com/petite/petite22.zip) and [Infania mirror](https://ftpmirror.infania.net/pub/pc/pack/petite22.zip) contain the same console, GUI and manual. The mirror also matches all DVD archive members. DVD RAR removed. |
| Packman 0.0.0.1 | [Official SourceForge release](https://sourceforge.net/projects/packmanpacker/files/0.0.0.1/packman-0.0.0.1.rar/download) found; direct requests returned HTTP 403 and browser download did not complete. Contents could not be compared, so the DVD RAR remains. |
| ASPack 2.11 | [NTU ZIP](http://ftp.ntu.edu.tw/pub/cpatch/a/aspack/source/aspack211.zip) downloaded; its Gentee installer has not been extracted and matched to the retained build. Keep the DVD RAR. |
| ASPack 2.2 | [Historical catalog](https://all-for-rus.narod.ru/pack.htm) points to iFolder; no working matching replacement verified. Keep the DVD RAR. |
| PECompact 2.79 beta d / 3.00.2 Retail | [Public mirror](https://ftpmirror.infania.net/pub/pc/pack/) supplies 2.98.6 (`pec2.zip`) and 3.02.2 (`pec3.zip`), not these builds. No matching public replacement verified; keep both RARs. |
| NSPack 3.7 cracked | [Packing Box's source lead](https://webscene.ir/tools/show/NsPack-and-crack-3.7) no longer resolved during review. No matching replacement verified; keep the RAR. |
| MEW 5 0.1 beta | No standalone public distribution verified; MEW 11 downloads do not replace this earlier tool. Keep the RAR. |
| PESpin 1.304 | [Kanxue lists the version](https://tool.kanxue.com/index-detail-63.htm), but a downloadable matching distribution was not verified; the original vendor host no longer resolved. Keep the RAR. |
| RLPack Full 1.21 ROGUE / WWPack32 1.20 Full Ghosthunter | No working matching standalone distributions verified. Public Basic/demo releases are different editions; keep both RARs. |

## Tested packers without retained fixtures

- **XPacker** The [Win32 MFC GUI](https://github.com/dreamxgn/XPacker/tree/e3f3f469e44ce5e3ce3d343e4c7c48eda4dc5a93/XPacker/XPacker) built with MSVC and the supplied `X86_Stub.exe`. The shared x86 EXE timed out twice on normal launch after packing. Wait, DLL and amd64 were not tested.

- **VXPack** With [0.98](https://github.com/VXPack/VXPack/tree/88040e8db6f77c68a51c8f48b5cb5dd14a5912e9), opening a shared x86 fixture appended a second PE after the intact original. Windows ran the original and the checks appeared to pass. Tested separately, the appended EXE exited with `0xc0000005` and the DLL timed out in `rundll32`. Both amd64 inputs remained unchanged.

- **Pack Master** The [archived pm10.zip](https://web.archive.org/web/20051210220253id_/http://www.exetools.com/files/compressors/win/pm10.zip) contains a 1.6 installer. The English GUI title and readme say 1.0, while the program banner says 1.6. Windows rejected the default x86 EXE as an invalid image. With the built-in NT loader alignment option, it exited with `0xc0000005`. The file alignment option did not change either outcome. DLL and amd64 were not tested.

- **nPack** NEOx's standalone compressor is distinct from NSPack. With both releases the x86 EXE exited with `0xc0000005` under the supplied defaults. Keeping relocations produced the same EXE failure and a timeout on the normal DLL call, including with file rebuilding and overlay saving disabled. No amd64 test was run.

- **Software Compress** The Lite edition reported successful compression of the shared x86 EXE, which then exited with `0xc0000005`. The bundled guide reserves DLL compression for the Full edition.

- **ANDpakk** ANDpakk2 0.18 produced an x86 EXE rejected with `0xc000007b`. A larger control build in the recommended size range failed with `0xc0000005`. The DLL output failed structural checks, and both amd64 inputs crashed the packer.

## Identity decisions

- **Sentinel UltraPro** is a documented SafeNet licensing SDK. The generic **UltraPro** rule has no confirmed vendor attribution and remains a separate lead.

The [PACKWIN rule](https://github.com/horsicq/Detect-It-Easy/blob/0b5454f21eea920a4444ae5d513da969555a221a/db/PE/packer_PACKWIN.2.sg) labels 1.01p. Its [SAC link](https://www.sac.sk/download/pack/packwin.zip) contains 1.0, whose manual explicitly excludes PE. Likewise the [32LiTE 0.02d product page](https://ibsensoftware.com/products_32LiTE.html) describes DOS programs. Neither release establishes a PE packing workflow for the corresponding detector label.

- `Pingvin` is a recorded PE section name for PEnguinCrypt. ReversingLabs documents PingvinCrypt unpacking and lists VBOWatch Protector as a YodaCrypt alias. Its table lists RCryptor and Russian Cryptor separately. The historical Vcrypt entry has no established connection to the current VCrypt Systems product. [Section dictionary](https://github.com/horsicq/XInfoDB/blob/5505fb5ff5153ce59b3405943e7636ec6e6448cf/info/PE.sections.txt#L335) · [Unpacking formats and aliases](https://docs.reversinglabs.com/General/SpectraCore/report-unpacking/) · [VCrypt Systems](https://vcryptsystem.com/Application-Protection/)
- An unpacking script covers Poly!Crypt 2.8. Its relationship to JLabSoftware PolyCrypt PE is unresolved. [Poly!Crypt 2.8 analysis script](https://github.com/xshows/ollydbg-script/blob/a6900722c747719ffe312dddd0ad2fa12b8ac97b/Poly%21Crypt/Poly%21Crypt%202.8%20OEP%20Finder.txt)

- **XComp / XPack:** related JoKo products share a cited download source in the [PIEtrace paper](https://www.cs.purdue.edu/homes/xyzhang/Comp/ase2013-kwon.pdf). Keep one family and record the actual tool per case. The DOS XPack attributed to Jauming Tseng is separate.
- **Code Virtualizer:** merge the Code Virtualizer and Oreans CodeVirtualizer labels. **DBPE / PE Lock Phantasm:** merge the Ding Boy labels based on the `dbpe12.zip` reference and overlapping versions; keep PELock and PELOCKnt separate.
- **Sentinel LDK, Protection Plus and VMProtect:** group their edition/SDK labels by product family. A managed edition or SDK signature alone does not prove native packing functionality.
- **Themida / WinLicense:** retain the shared family label; identify the actual product in each case. **Enigma Protector / Enigma Virtual Box:** retain separate protector and bundler entries.
- Keep nPack/NSPack, RLP/RLPack, North Star PE Shrinker/NSPack, the two ExeShield namesakes, BlindSpot Framework/legacy BlindSpot, Beria/Berio, Fish PE/FishPE Shield, and Obsidian/Obsidium projects separate pending provenance.
- Shared signature bytes do not establish aliases: Anskya Binder/MicroJoiner, AHpacker/ExE Pack and Inquartos/Yoda remain separate. PackLite is an unresolved benchmark label, not an established alias of PKLite32.

OllyDbg folder names can mislead: `NPack 1.1 OEP Finder` is under `NsPack/`; `SoftSentry/` also contains Stone's scripts; Gie-Protector is under `G!X Protector/`; FakeSigner is under `DotFix NiceProtect/`. The ExeShield script names ARM Protector 0.1 and does not resolve the ExeShield namesakes. Attribute scripts by their contents.

## Scope decisions

Code virtualization converts selected instructions into bytecode for an embedded interpreter. File virtualization gives an application access to bundled dependencies. A self-extracting launcher may simply unpack files to disk. Product categories describe documented capabilities. The packer README records which features were exercised on each fixture.

F-Secure documents PeCancer on malware samples. A general-purpose distribution or a benign reference case would establish its relevance to this collection. [F-Secure on PeCancer](https://www.f-secure.com/v-descs/packed-w32-pecan-a)

DIET, LZEXE and F-XLOCK appear in UNP's DOS documentation. Doctor Web describes FLY-CODE as an unpacking technology. [UNP author's supported formats](https://bencastricum.nl/unp/) · [Doctor Web technology overview](https://st.drweb.com/static/new-www/files/2012/20_years_270x210mm_en.pdf)

| Excluded material | Reason |
| --- | --- |
| Named malware-specific packers and generic malware labels | Outside the reusable PE tool inventory. |
| DOS/COM-only tools, data archivers, unpackers and compiler labels | Do not establish a tool that packs a PE. Placement under DiE's `db/PE` is insufficient. |
| Script/language bundles and document/media viewers | The primary input is a script or document without a standalone PE or CLR assembly to recover. |
| Anti-cheat and licensing component signatures | Component detection alone does not establish a reusable packing envelope. |
| Signature masking and static-only obfuscation | Test detector robustness or deobfuscation without an established runtime unpacking layer. |
| Shellcode injection wrappers | Pack an added payload rather than the original application. |
| Generic or unresolved identities | Insufficient evidence for an independent packer family. |

[Managed PE cases](fixtures/clr/) include compressed CLR executables, embedded assembly dependencies and .NET SDK single-file bundles. Identify the target framework and distinguish the outer PE architecture from the managed assembly platform. Verify the original markers and behavior. Report byte recovery separately for each assembly when the format preserves it. A native apphost alone does not demonstrate bundling.

Native licensing envelopes, code virtualization and bundling remain eligible. [Appacker](https://github.com/SerGreen/Appacker) can bundle native applications despite its managed implementation. [Ryujin](https://github.com/keowu/Ryujin) includes code encryption and virtualization; [Alcatraz](https://github.com/weak1337/Alcatraz) and [xObf](https://github.com/d35ha/xObf) were excluded as static transformations.

[Malware_HW2_b](https://github.com/Punfake/Malware_HW2_b) remains eligible because it documents packing arbitrary PE inputs. [Packed-Infected-PE](https://github.com/huykingsofm/Packed-Infected-PE) was excluded because it packs added MessageBox shellcode. Product names alone do not decide scope. PACE and SecuROM support/unpacking references do not establish access to a developer-side packing workflow.

## DiE research clues

The reviewed [PE database](https://github.com/horsicq/Detect-It-Easy/tree/0b5454f21eea920a4444ae5d513da969555a221a/db/PE) was filtered to `.sg` filenames containing `packer_`, `protector_`, `cryptor_`, `obfuscator_` or `joiner_`. This covered 451 rules, not the whole database or 451 distinct products. Direct rule links remain in the [index](README.md#packer-indexes).

A rule's `.2.sg` suffix is not a packer version. Signature bytes, labels and architecture predicates are research leads, not a complete support matrix. Prefer product documentation when assigning mechanisms: Crinkler is a compressing linker; PEBundle is an application bundler.

Potential fixture checks from the rules:

- Fatpack: native 64-bit/TLS checks and resource versus section payload storage.
- BoxedApp: TLS, sections, demo markers, modified stubs and bundled dependencies.
- Windows PE Packer: PE32 layout and modified section/import paths.
- AlushPacker: import order, Rich signature and packed-section checks.
- Code Virtualizer and ReWolf Virtualizer: code recovery criteria beyond decompression.

These clues have not been verified through local cases. The source review used the pinned DiE database above, [Awesome's Tools section](https://github.com/packing-box/awesome-executable-packing/blob/9e41a9b10b45535c1278259129ec8eaf287b8a42/README.md#wrench-tools), and the pinned Packing Box and OllyDbg links above.
