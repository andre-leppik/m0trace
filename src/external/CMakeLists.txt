#
# Copyright (c) 2026 Andre Leppik
# SPDX-License-Identifier: MIT
#

# ====================================================================
# Includes
# ====================================================================
include(FetchContent)

# ====================================================================
# Segger RTT Component and Setup
# ====================================================================

# Fetch Segger RTT from github
# --------------------------------------------------------------------
FetchContent_Declare(
  RTT
  GIT_REPOSITORY https://github.com/SEGGERMicro/RTT.git
  GIT_TAG        main
)
FetchContent_MakeAvailable(RTT)

# As no CMake file is part of teh repo we need to create the library
# --------------------------------------------------------------------
add_library(segger_rtt STATIC
  ${rtt_SOURCE_DIR}/RTT/SEGGER_RTT.c
  )
  
  # Add RTT include paths
  # --------------------------------------------------------------------
target_include_directories(segger_rtt PUBLIC
  ${rtt_SOURCE_DIR}/RTT
  ${CMAKE_SOURCE_DIR}/src/external/config
)
