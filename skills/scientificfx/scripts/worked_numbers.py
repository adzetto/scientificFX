"""Worked numbers quoted in the expanded report text (independent of the Codex and agy runs).

Run:  python verification/worked_numbers.py
Prints every number used in the text and writes verification/worked_numbers.log.
Symbolic steps (buoyancy ratio, mixture rule, moisture sensitivity) are checked with SymPy at the end.
"""
import math
from pathlib import Path

import sympy as sp

out = []


def p(s=""):
    out.append(s)
    print(s)


def rho_w(t):
    """Density of air free water, kg/m3 (Tanaka et al. 2001)."""
    return 999.97495 * (1 - (t - 3.983035) ** 2 * (t + 301.797) / (522528.9 * (t + 69.34881)))


GS = 2.700
RW20 = rho_w(20.0)

# 1. temperature factor K and the error when it is left out ------------------------------------------------
p("1. K = rho_w(T)/rho_w(20 C)")
for t in (16, 18, 20, 22, 24, 25, 26, 28, 30):
    p(f"   T = {t:2d} C  rho_w = {rho_w(t):8.3f} kg/m3  K = {rho_w(t) / RW20:.5f}")
for t in (22, 25, 30):
    K = rho_w(t) / RW20
    p(f"   K left out at {t} C: reported {GS / K:.4f} instead of {GS:.4f}  (error {GS / K - GS:+.4f})")
beta = -(rho_w(25.5) - rho_w(24.5)) / rho_w(25.0)
p(f"   volumetric expansion of water at 25 C: {beta:.3e} 1/K")

# 2. reference temperature 4 C versus 20 C --------------------------------------------------------------------
r4 = rho_w(3.983035)
p("2. reference water at 4 C instead of 20 C")
p(f"   rho_w(4 C) = {r4:.3f}, ratio rho_w(20)/rho_w(4) = {RW20 / r4:.6f}, Gs 2.700 becomes {GS * RW20 / r4:.4f}")

# 3. soils with gravel: combined specific gravity -------------------------------------------------------------
p("3. combined Gs, 20 % retained on 4.75 mm (G1 = 2.65), 80 % passing (G2 = 2.72)")
R, P, G1, G2 = 20.0, 80.0, 2.65, 2.72
Gavg = 1.0 / (R / (100 * G1) + P / (100 * G2))
p(f"   harmonic (correct) {Gavg:.4f}, arithmetic (wrong) {(R * G1 + P * G2) / 100:.4f}")

# 4. air buoyancy -----------------------------------------------------------------------------------------------
p("4. air buoyancy, steel reference weights 8000 kg/m3")
rho_cal = 8000.0
rho_s = GS * RW20
for rho_a in (1.10, 1.17, 1.20, 1.25):
    f_mass = (1 - rho_a / rho_cal) / (1 - rho_a / rho_s)          # m_true / m_reading for the dry soil
    d854 = (rho_s - rho_a) / (RW20 - rho_a) / (rho_s / RW20)        # (Gs read)/(Gs true), four weighings
    p(f"   rho_a = {rho_a:.2f}: CLSIP mass factor {f_mass:.6f} (uncorrected Gs {GS / f_mass - GS:+.5f}); "
      f"D854 ratio {d854:.6f} (uncorrected Gs {GS * (d854 - 1):+.5f})")
m_true = 120.001
f117 = (1 - 1.17 / rho_cal) / (1 - 1.17 / 2695.0)
p(f"   sample calculation: reading {m_true / f117:.4f} g x {f117:.6f} = {m_true:.3f} g")

# 5. thermal expansion of the reference spheres and of the grains --------------------------------------------
p("5. thermal expansion between 20 C (certificate) and 25 C (test)")
alpha_316 = 16.0e-6
dv = 3 * alpha_316 * 5.0
v_cert = 40.002 / (1 + dv)
p(f"   316 steel spheres: 3 alpha dT = {dv:.2e}; certificate {v_cert:.4f} cm3 at 20 C -> {v_cert * (1 + dv):.4f} at 25 C")
p(f"   Gs error if the sphere correction is left out: {GS * dv:+.5f}")
beta_q = 7.5e-6 + 2 * 13.7e-6            # quartz, parallel and perpendicular to c axis, near room temperature
beta_c = 26.0e-6 - 2 * 6.0e-6            # calcite
for name, b in (("quartz", beta_q), ("calcite", beta_c)):
    p(f"   {name}: volumetric {b:.2e} 1/K, over 5 K the grains are {b * 5:.2e} larger, Gs(20) - Gs(25) = {GS * b * 5:+.5f}")

# 6. hygroscopic moisture -------------------------------------------------------------------------------------
p("6. moisture picked up after drying (adsorbed water density 1.0 g/cm3)")
Ms = 100.0
Vs = Ms / (rho_s / 1000)
for dw in (0.0001, 0.0002, 0.001, 0.005, 0.01):
    g_gas = Ms * (1 + dw) / (RW20 / 1000 * (Vs + dw * Ms / 1.0))
    g_d854 = Ms * (1 + dw) / (dw * Ms + RW20 / 1000 * Vs) * (1.0)      # method B, water fills the flask
    p(f"   dw = {dw * 100:5.2f} %: gas method {g_gas:.4f} ({g_gas - GS:+.4f}), D854 method B {g_d854:.4f} ({g_d854 - GS:+.4f})")

# 7. soil mechanics consequences ------------------------------------------------------------------------------
p("7. consolidation settlement, NC clay H = 4 m, Cc = 0.30, s0 = 80 kPa, ds = 60 kPa, w0 = 35 %")
Cc, H, s0, ds, w0 = 0.30, 4.0, 80.0, 60.0, 0.35
for g in (2.60, 2.65, 2.70, 2.75, 2.80):
    e0 = w0 * g
    S = Cc * H / (1 + e0) * math.log10((s0 + ds) / s0)
    p(f"   Gs = {g:.2f}: e0 = {e0:.4f}, S = {S * 1000:.1f} mm")
e0 = w0 * GS
p(f"   dS/S per 0.05 in Gs = {-w0 * 0.05 / (1 + e0) * 100:+.2f} %")
p("   void ratio from dry density, e = Gs rho_w/rho_d - 1, rho_d = 1.60 Mg/m3:")
for g in (2.65, 2.70, 2.75):
    p(f"   Gs = {g:.2f}: e = {g * 0.998207 / 1.60 - 1:.4f}")
p("8. critical hydraulic gradient i_c = (Gs - 1)/(1 + e)")
for e in (0.5, 0.7, 1.0):
    p("   e = {:.1f}: ".format(e) + ", ".join(f"Gs {g:.2f} -> {(g - 1) / (1 + e):.3f}" for g in (2.60, 2.70, 2.80)))
p(f"   d(ic)/ic per 0.05 in Gs at Gs 2.70: {0.05 / 1.70 * 100:.2f} %")
p("9. hydrometer")
for d in (-0.05, 0.05):
    dD = math.sqrt((GS - 1) / (GS + d - 1)) - 1
    a = lambda g: 1.65 * g / ((g - 1) * 2.65)
    p(f"   dGs = {d:+.2f}: dD/D = {dD * 100:+.2f} %, da/a = {(a(GS + d) / a(GS) - 1) * 100:+.2f} %")

# 8. trapped air: rise and dissolution ------------------------------------------------------------------------
p("10. air bubbles in the slurry (water 20 C)")
mu, g0 = 1.0016e-3, 9.81
for r in (1e-6, 1e-5, 1e-4):
    v = 2 / 9 * (998.2 - 1.2) * g0 * r * r / mu
    p(f"   r = {r * 1e6:5.0f} um: Stokes rise {v:.2e} m/s, 50 mm in {0.05 / v:.0f} s (clean surface about 1.5 times faster)")
D, L = 2.0e-9, 0.020           # diffusivity of air in water, Ostwald coefficient (dissolved over gas concentration)
for r in (1e-4, 5e-4):
    for f in (0.25, 0.75):
        t = r * r / (2 * D * L * (1 - f))
        p(f"   r = {r * 1e6:4.0f} um, water {f * 100:.0f} % saturated: dissolves in {t:6.0f} s = {t / 3600:.2f} h")

# 9. SymPy checks ---------------------------------------------------------------------------------------------
ra, rs, rw, rc, Vs_, Vp, Mp, dw_, rad = sp.symbols("rho_a rho_s rho_w rho_c V_s V_p M_p d_w rho_ad", positive=True)
k = 1 / (1 - ra / rc)                                   # reading = (true mass - air displaced) * k
W1 = (Mp - ra * Vp) * k                                 # glass mass and volume lumped: only differences matter
W2 = W1 + (rs - ra) * Vs_ * k
W4 = W1 + (rw - ra) * Vp * k
W3 = W1 + ((rs - ra) * Vs_ + (rw - ra) * (Vp - Vs_)) * k
G_read = sp.simplify((W2 - W1) / ((W4 - W1) - (W3 - W2)))
ok1 = sp.simplify(G_read - (rs - ra) / (rw - ra)) == 0
g1, g2, f1 = sp.symbols("G_1 G_2 f_1", positive=True)
Ms_ = sp.symbols("M_s", positive=True)
Vtot = f1 * Ms_ / (g1 * rw) + (1 - f1) * Ms_ / (g2 * rw)
ok2 = sp.simplify(Ms_ / (rw * Vtot) - 1 / (f1 / g1 + (1 - f1) / g2)) == 0
Gapp = Ms_ * (1 + dw_) / (rw * (Ms_ / rs + dw_ * Ms_ / rad))
slope = sp.simplify(sp.diff(Gapp, dw_).subs(dw_, 0) / (rs / rw))
ok3 = sp.simplify(slope - (1 - rs / rad)) == 0
p("11. SymPy: D854 reading with buoyancy equals (rho_s - rho_a)/(rho_w - rho_a): " + str(ok1))
p("    SymPy: mixture rule 1/G = f1/G1 + (1 - f1)/G2: " + str(ok2))
p("    SymPy: moisture sensitivity dG/G = (1 - rho_s/rho_ad) dw: " + str(ok3))

Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n", encoding="utf-8")
