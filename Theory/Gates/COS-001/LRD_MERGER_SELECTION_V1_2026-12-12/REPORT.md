# Little-red-dot merger-burst selection — 12 December 2026

## Result

An envelope can form without making its host observable as a little red dot.
In this per-burst control, brightness and red optical colour can select
opposite ranges of stellar light. Six of the 36 registered fixtures have
positive envelope residence and zero residence after both optical cuts.
Across the grid the selected fraction of mean envelope lifetime ranges from
zero to 0.950. The initial mass distribution and all host inputs are
diagnostic fixtures.

## Calculation

Using equations 42, 44–46, 49, 70–71 and 75 of the [merger-compaction
model](https://arxiv.org/html/2612.04417v1), let (Y) denote the total
available BH mass gain from the burst, (a=t_{\rm Edd}/t_{\rm eff}) and
(x=\tau/t_{\rm eff}). Then (m=m_0+Y(1-e^{-x})) and
(f_{\rm Edd}=aYe^{-x}/m). This calculation uses the published fiducial
threshold (f_{\rm thr}=10^{0.32}>1), so the model uses the Eddington
luminosity throughout the observable part of the burst.

For a fixed stellar 5100 Å luminosity per Å (L_*) and a per-solar-mass
envelope luminosity per Å (\ell), brightness requires
(m\ge(L_{\rm cut}-L_*)/\ell), while optical slope requires
(m\ge bL_*/\ell). The blackbody at 4500 K and the stellar
(L_\lambda\propto\lambda^{-2}) give (b=1.58627) directly from the
4000 Å and 5500 Å slope. The adopted Eddington conversion is
(1.26\times10^{38}\ {\rm erg\,s^{-1}}\) per solar mass. The resulting
(\ell=1.11503\times10^{34}\ {\rm erg\,s^{-1}\,\mathring{A}^{-1}}\)
per solar mass. For the declared colour and brightness cuts, the minimum
required BH mass falls with starlight until
(L_*=L_{\rm cut}/(1+b)\simeq1.93\times10^{39}\) erg/s/Å and rises
thereafter.

The envelope end is (x=\ln[(a+f_{\rm thr})Y/(f_{\rm thr}(m_0+Y))])
when this is positive. The optical start is found by inverting the strictly
increasing (m(x)). Intersect the two windows and average their duration
over the declared log-uniform initial mass fixture. An independent
integration in burst age uses the admissible initial-mass interval at
each age. Both routes agree to (3.59\times10^{-13}t_{\rm eff}) on the
full grid. Input pins, nested-selection assertions and byte-exact replay
are included in the checkpoint.

## Example and implication

At (Y=3\times10^5M_\odot) and (a=100), mean envelope residence is
(3.442t_{\rm eff}) regardless of (L_*). The optical cuts reduce the
mean visible residence to (0.953,1.402,1.035,0) at the four ascending
stellar luminosities. At (L_*=3\times10^{39}\) erg/s/Å, replacing the
exact contrast by 1.6 shifts (1.035) to (1.020t_{\rm eff}).

Population abundance requires the luminosity history in equation 66,
the evolving BH mass distribution and delayed merger rate, the halo and
spin weights, and each survey selection. The present result establishes
a per-event control for that integration. The merger, SIDM and ITSM
population comparison remains open. Rule-9 review is deferred and no
physics gate is cleared.
