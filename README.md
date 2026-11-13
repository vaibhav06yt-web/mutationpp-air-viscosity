# Air Dynamic Viscosity with Mutation++ (WSL + CMake)

Computes the dynamic viscosity of an 11-species air model (`air_11`) with the
[Mutation++](https://github.com/mutationpp/Mutationpp) library, built on
Windows through WSL 2 and VS Code, and plots the results with Python.

This repository accompanies a CCA report for the course *Modeling of transport
process in CFD of hypersonic flows*. The full report is in
[`report/CCA_Report.pdf`](report/CCA_Report.pdf).

Two quantities are computed from 200 K to 20 000 K in steps of 200 K:

| Program | Output file | What it computes |
|---|---|---|
| `main.cpp` (`my_simulation`) | `viscosity_data2.txt` | Pure-species viscosity of all 11 species |
| `main_mixture.cpp` (`air_mixture`) | `viscosity_data3.txt` | Equilibrium air-mixture viscosity at 1 atm |

## Requirements

- WSL 2 with Ubuntu (the report used Ubuntu 22.04), or any Linux system
- GCC (C++14), CMake 3.10 or newer, Git
- Eigen3 headers: `sudo apt install libeigen3-dev`
- Mutation++ (the report used v1.0.0)
- Python 3 with `pandas` and `matplotlib`

## 1. Install Mutation++

```bash
cd ~
git clone https://github.com/mutationpp/Mutationpp.git
cd Mutationpp && mkdir build && cd build
cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=$HOME/Mutationpp/install ..
make -j$(nproc) && make install
```

Add the following to `~/.bashrc`, then run `source ~/.bashrc`:

```bash
export MPP_DATA_DIRECTORY=$HOME/Mutationpp/install/data   # folder that contains mixtures/air_11.xml
export LD_LIBRARY_PATH=$HOME/Mutationpp/install/lib:$LD_LIBRARY_PATH
export CMAKE_PREFIX_PATH=$HOME/Mutationpp/install:$CMAKE_PREFIX_PATH
```

If your install does not contain a `data` folder, point `MPP_DATA_DIRECTORY`
to the `data/` folder of the cloned Mutation++ repository instead. A wrong
value gives `M++ error: file not found ... mixtures/air_11.xml`.

## 2. Build this project

```bash
git clone <your-repo-url>
cd mutationpp-air-viscosity
mkdir -p build && cd build
cmake ..            # or: cmake .. -DMUTATIONPP_ROOT=/path/to/Mutationpp/install
make
```

`CMakeLists.txt` looks for Mutation++ in `$HOME/Mutationpp/install` by default.
Use `-DMUTATIONPP_ROOT=...` and `-DEIGEN3_INCLUDE_DIR=...` if yours differ.

## 3. Run

```bash
./my_simulation > viscosity_data2.txt
./air_mixture   > viscosity_data3.txt
```

The results from one run are stored in [`data/`](data/).

## 4. Plot

The scripts read the data files from the current folder:

```bash
cd data
python3 ../main.py     # species viscosities (log scale)
python3 ../main2.py    # air-mixture viscosity
```

## Results

| Species viscosities | Air-mixture viscosity |
|---|---|
| ![species](figures/fig1_species.png) | ![mixture](figures/fig2_mixture.png) |

- Every species increases in viscosity with temperature.
- The five ions are roughly two to four orders of magnitude below the neutrals.
- The equilibrium air mixture peaks near 10 200 K (about 2.45e-4 Pa.s) and then
  falls as the gas ionizes.

## Method notes

- **Mixture viscosity:** `Mixture::equilibrate(T, P)` at 1 atm, then
  `Mixture::viscosity()`.
- **Species viscosity:** the state vector is set with only one species at a
  non-zero density (`setState`), so `viscosity()` returns that species' pure
  viscosity.

## Repository layout

```
CMakeLists.txt       build file (two executables)
main.cpp             species viscosity program
main_mixture.cpp     air-mixture viscosity program
main.py, main2.py    plotting scripts
data/                output files from one run
figures/             plots of the results
report/              CCA report (PDF)
```

## Reference

J. B. Scoggins et al., "Mutation++: MUlticomponent Thermodynamic And Transport
properties for IONized gases in C++," *SoftwareX*, vol. 12, 2020.
