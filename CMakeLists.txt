cmake_minimum_required(VERSION 3.10)
project(MyCFDProject LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Install prefix of Mutation++ (override with -DMUTATIONPP_ROOT=/path/to/install)
set(MUTATIONPP_ROOT "$ENV{HOME}/Mutationpp/install" CACHE PATH "Mutation++ install prefix")
# Eigen3 headers (override with -DEIGEN3_INCLUDE_DIR=...)
set(EIGEN3_INCLUDE_DIR "/usr/include/eigen3" CACHE PATH "Eigen3 include directory")

list(APPEND CMAKE_PREFIX_PATH "${MUTATIONPP_ROOT}")
find_package(mutation++ REQUIRED)

# Species viscosities (main.cpp) and air-mixture viscosity (main_mixture.cpp)
add_executable(my_simulation main.cpp)
add_executable(air_mixture main_mixture.cpp)

foreach(tgt my_simulation air_mixture)
  target_include_directories(${tgt} PRIVATE "${MUTATIONPP_ROOT}/include" "${EIGEN3_INCLUDE_DIR}")
  target_link_directories(${tgt} PRIVATE "${MUTATIONPP_ROOT}/lib")
  target_link_libraries(${tgt} mutation++)
endforeach()
