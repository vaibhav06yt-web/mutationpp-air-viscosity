#include <mutation++/mutation++.h>
#include <iostream>
#include <vector>

using namespace Mutation;

int main() {
    // The primary access to the library is through a Mixture object.
    MixtureOptions opts("air_11");
    Mixture mix(opts);

    int ns = mix.nSpecies();
    
    // Print header row with species names
    std::cout << "T(K)";
    for (int i = 0; i < ns; ++i) {
        std::cout << "\t" << mix.speciesName(i);
    }
    std::cout << "\n";

    // Loop from 200K to 20000K with a 200K gap
    for (double T = 200.0; T <= 20000.0; T += 200.0) {
        std::cout << T;
        
        // Loop over each species to isolate its pure viscosity
        for (int i = 0; i < ns; ++i) {
            // Isolate the species by zeroing out all other densities
            std::vector<double> rho(ns, 0.0);
            
            // Set an arbitrary non-zero density for the target species.
            // (Dynamic viscosity of an ideal gas is pressure/density-independent)
            rho[i] = 1.0; 
            
            // Set the local state-vector explicitly using densities and temperature
            // The integer '1' tells the StateModel to interpret the arrays as rho_i and T
            double T_arr[1] = {T};
            mix.setState(rho.data(), T_arr, 1);
            
            // With the state-vector restricted to one species, the closure of transport 
            // fluxes for the mixture viscosity equals the pure species viscosity
            std::cout << "\t" << mix.viscosity();
        }
        std::cout << "\n";
    }

    return 0;
}