cmake_minimum_required(VERSION 3.24)
project(pebundle_hosts LANGUAGES C)
if(NOT MSVC OR NOT CMAKE_SIZEOF_VOID_P EQUAL 4)
    message(FATAL_ERROR "Build the hosts with x86 MSVC.")
endif()
set(FIXTURES "${CMAKE_CURRENT_SOURCE_DIR}/../../../fixtures")
set(CMAKE_C_FLAGS_RELEASE "/Od /Ob0 /DNDEBUG")

function(add_host target)
    add_executable(${target} ${target}.c "${FIXTURES}/src/basic_exe.c" "${FIXTURES}/src/secrets.c")
    target_compile_features(${target} PRIVATE c_std_11)
    target_compile_options(${target} PRIVATE /W4 /WX /utf-8 /GS- /Zl /Oi-)
    target_link_options(${target} PRIVATE /NODEFAULTLIB /INCREMENTAL:NO
        /DYNAMICBASE /NXCOMPAT /FIXED:NO /MANIFEST:NO /OPT:NOREF /OPT:NOICF
        /MERGE:.markx=.text /IGNORE:4254 /ENTRY:BundleEntry@0 /SUBSYSTEM:CONSOLE)
    target_link_libraries(${target} PRIVATE kernel32)
endfunction()

add_host(dynamic)
add_host(import)
target_link_libraries(import PRIVATE "${FIXTURES}/bin/x86/link/basic.lib")
