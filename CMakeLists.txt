#
# Copyright (c) 2026 Andre Leppik
# SPDX-License-Identifier: MIT
#

# ====================================================================

cmake_minimum_required(VERSION 3.12)
set(CMAKE_VERBOSE_MAKEFILE OFF)

# Pull in SDK (must be before project)
include(scripts/cmake/pico_sdk_import.cmake)
include(scripts/cmake/pico_extras_import_optional.cmake)

project(m0trace C CXX ASM)
set(CMAKE_C_STANDARD 11)

if (PICO_SDK_VERSION_STRING VERSION_LESS "1.5.1")
    message(FATAL_ERROR "Raspberry Pi Pico SDK version 1.5.1 (or later) required. Your version is ${PICO_SDK_VERSION_STRING}")
endif()

set(PICO_DEOPTIMIZED_DEBUG 1)
set(PICO_EXAMPLES_PATH ${PROJECT_SOURCE_DIR})

# Initialize the SDK
pico_sdk_init()

include(scripts/cmake/example_auto_set_url.cmake)

# Add blink example
add_subdirectory(src)

add_compile_options(-Wall
        -Wno-format          # int != int32_t as far as the compiler is concerned because gcc has int32_t as long int
        -Wno-unused-function # we have some for the docs that aren't called
        )
if (CMAKE_C_COMPILER_ID STREQUAL "GNU")
    add_compile_options(-Wno-maybe-uninitialized)
endif()
