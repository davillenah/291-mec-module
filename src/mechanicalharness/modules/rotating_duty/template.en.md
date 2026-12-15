# Introduction

This document presents the power of @@MACHINES@@ rotating machines, pumps and fans, at their duty point, and the motor of the declared list that drives each.

# Design data

Each machine is declared with its flow, the density of the fluid and its head (pumps) or total pressure (fans), with the efficiency of the machine and its source (@@EFFICIENCY_SOURCES@@). The motor is chosen with a margin of @@MARGIN@@ over the shaft power (@@MARGIN_SOURCE@@) among the ratings @@RATINGS@@ kW (@@RATINGS_SOURCE@@).

# General calculation methodology

The hydraulic power of a pump and that of a fan are:

$$P_h = \rho\,g\,Q\,H \qquad P_h = Q\,\Delta p$$

The shaft power and the required motor power are:

$$P_e = \frac{P_h}{\eta} \qquad P_r = k\,P_e$$

Where:

- $\rho$: density of the fluid, in kg/m³.
- $g$: standard gravity, 9.80665 m/s².
- $Q$: flow, in m³/s.
- $H$: pump head, in m of the pumped fluid.
- $\Delta p$: total pressure of the fan, in Pa.
- $\eta$: efficiency of the machine at its duty point.
- $k$: motor margin.

The smallest motor of the list whose rating is not below $P_r$ is adopted.

# Calculation

@@TABLE@@

# Results

The installed power of the chosen motors adds up to @@TOTAL_MOTOR@@ kW.

# Conclusions

@@OPEN_MATTERS@@

# References

- Hydraulic power of pumps and fans, by definition.
- Efficiencies, margin and motor list declared by the project, with their source.

# Annexes

## Annex A - Input data

The inputs are the machines with their kind, service, flow, fluid density, head or pressure and efficiency, the motor margin and the list of motor ratings.
