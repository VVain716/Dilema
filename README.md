# Dilemma-strategies
## Overview
Project that pits two strategies for the prisoner's dilema against each other, inspired from Dr. Axelrod's study.

NOTE: Project was made much earlier, committed to Github now

## How the experiment works
The goal for each strategy is to get the most points possible in a simulation of 500 iterations of the prisoner's dilema. Each strategy (which is written in c) is given one parameter as input: an array of all the previous actions. The strategy must decide the suitable action based on the previous results in order to maximize success

## Scoring

Scoring for algorithms are based on this table
<table>
  <tr>
  <td width="220px" style="text-align:center">Algorithm 1/Algorithm 2</td>
  <td width="220px"style="background-color: green; color: white; text-align: center">Cooperate</td>
  <td width="220px"style="background-color: red; color: white; text-align: center">Defect</td>
  </tr>
  <tr>
  <td width="200px"style="background-color: green; color: white; text-align: center">Cooperate</td>
  <td>(3, 3)</td>
  <td>(0, 5) [NOTE: 5 for defector]</td>
  </tr>
  <tr>
  <td width="200px"style="background-color: red; color: white; text-align: center">Defect</td>
  <td>(5, 0) [NOTE: 5 for defector]</td>
  <td>(1,1) </td>
  </tr>
</table>

## How to run

Run the command: python3 [lib1] [lib2]
where [lib1] and [lib2] represent the .so files
