#include <mutation++/mutation++.h>
#include <iostream>
#include <iomanip>

using namespace Mutation;

int main() {
    // 11-species air mixture shipped with Mutation++
    MixtureOptions opts("air_11");
    Mixture mix(opts);

    const double P = 101325.0;   // pressure: 1 atm [Pa]

    // Header line is skipped by main2.py (skiprows=1)
    std::cout << "# T [K]\tmu [Pa-s]\tmu [cP]\n";
    std::cout << std::scientific << std::setprecision(6);

    // Same temperature range and step as the species calculation
    for (double T = 200.0; T <= 20000.0; T += 200.0) {
        mix.equilibrate(T, P);          // equilibrium composition at (T, P)
        double mu = mix.viscosity();    // mixture dynamic viscosity [Pa.s]
        std::cout << T << "\t" << mu << "\t" << mu * 1000.0 << "\n";   // 1 Pa.s = 1000 cP
    }
    return 0;
}
