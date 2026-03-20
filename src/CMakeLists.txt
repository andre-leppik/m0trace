#
# Copyright (c) 2026 Andre Leppik
# SPDX-License-Identifier: MIT
#

# ====================================================================

set(CMAKE_BUILD_TYPE Debug)

add_executable(${CMAKE_PROJECT_NAME}
        main.c
        m0trace.c
)

set_source_files_properties(main.c PROPERTIES COMPILE_FLAGS "-finstrument-functions")

target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
        configNUMBER_OF_CORES=1
)

target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE
        ${CMAKE_CURRENT_LIST_DIR}/
)

add_subdirectory(external)

target_link_libraries(${CMAKE_PROJECT_NAME}
        pico_stdlib
        hardware_clocks
        segger_rtt
)

pico_enable_stdio_uart(${CMAKE_PROJECT_NAME} 1)
pico_add_extra_outputs(${CMAKE_PROJECT_NAME})

example_auto_set_url(${CMAKE_PROJECT_NAME})
