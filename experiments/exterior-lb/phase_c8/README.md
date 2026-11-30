# Rank-two projected lift exclusion

Run in this directory:
```sh
python all7.py
g++ -O3 common.cpp -o common && ./common
g++ -O3 complete.cpp -o complete && ./complete
python verify.py
```
Requires Python with NumPy and a C++ compiler supporting unsigned 128-bit integers. These scripts reproduce the exact necessary-condition enumeration. The final two scripts must give zero survivors and 36 independently rechecked failures on the all-ones slice. The intermediate unnormalized count is six times the normalized count. The archive scripts were transcribed from the locally executed scripts with minor cleanup (removing unused witness output and adding an explicit return); results.txt records actual local output. No general rank-six exclusion is claimed.
