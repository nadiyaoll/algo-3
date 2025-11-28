# Kasus 1 – Hitung Tekanan (P) dari PV = nRT
# Diketahui:
# n = 2 mol
# V = 10 L → harus dikonversi ke m^3
# T = 27°C → harus dikonversi ke Kelvin
# R = 8.314 J/(mol·K)

# -----------------------------
# 1. Input nilai
n = 2                   # mol
V_liter = 10            # liter
T_celsius = 27          # °C

# -----------------------------
# 2. Konversi satuan ke SI
V = V_liter / 1000      # liter → m^3
T = T_celsius + 273.15  # Celsius → Kelvin

R = 8.314               # konstanta gas ideal

# -----------------------------
# 3. Hitung tekanan
P = (n * R * T) / V     # hasil dalam Pascal (Pa)

# -----------------------------
# 4. Tampilkan hasil
print("=== Kasus 1 – Hitung Tekanan (P) ===")
print(f"Jumlah mol (n)     : {n} mol")
print(f"Volume (V)         : {V} m^3")
print(f"Suhu (T)           : {T} K")
print(f"Tekanan gas (P)    : {P} Pa")