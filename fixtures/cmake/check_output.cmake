# Entry point for build trees configured before the Python output checker.
cmake_minimum_required(VERSION 3.24)
find_package(Python3 3.8 REQUIRED COMPONENTS Interpreter)
set(args "--program=${PROGRAM}" "--expected=${EXPECTED}")
if(DEFINED ARGUMENT)
    list(APPEND args "--argument=${ARGUMENT}")
endif()
if(DEFINED WORKING_DIRECTORY)
    list(APPEND args "--working-directory=${WORKING_DIRECTORY}")
endif()
execute_process(
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_LIST_DIR}/../scripts/check_output.py" ${args}
    COMMAND_ERROR_IS_FATAL ANY)
