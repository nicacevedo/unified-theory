"""Two explanatory figures for the rare-pulse review manuscript.
Run from repository root: python 04_Experiments/plot_rare_pulse_review.py --out figures
The rational certificate is authoritative; the plotted smooth envelope is illustrative.
"""
import argparse
import contextlib
import io
from fractions import Fraction as F
from pathlib import Path
import runpy
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('figures'))
    parser.add_argument('--certificate', type=Path, default=Path(__file__).with_name('check_reduced_certificate.py'))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    # Execute the unchanged exact certificate, including all witness checks.
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        ns = runpy.run_path(str(args.certificate))
    print(output.getvalue(), end='')
    rows = re.findall(r'^(R|C) eta (\S+) P upper \S+ square (\S+) G0 lower', output.getvalue(), re.M)
    assert len(rows) == 3
    witnesses = {(kind, float(eta)): float(score) for kind, eta, score in rows}
    B, s, fmax, logs = (ns[k] for k in ('B', 's', 'fmax', 'logs'))
    n = 100
    # Reconstruct each rational cell's square bound and verify the exact maxima.
    def cells(kind):
        vals = []
        for i in range(n):
            l, h = F(i,n), F(i+1,n)
            t = max(F(1), 2*l/(fmax*(1-l*l)))
            loglo = logs(t)[0]
            psi = (1-1/t)*loglo if kind == 'R' else max(F(0),loglo-1+1/t)
            pu = min(F(1,2), fmax*(1-l)/(2*l)) if l else F(1,2)
            m = F(1,4) if l <= F(1,2) <= h else max(l*(1-l),h*(1-h))
            den = 2*s+(1-h)*logs((1+l)/(1-l))[0]/2+psi
            vals.append(min(fmax*h/(2*(1+fmax)*(1-pu)), B*m/((1-pu)*den)))
        assert max(vals) == ns['bounds'][kind][0]
        return np.asarray(vals, dtype=float)

    plt.rcParams.update({'font.size':9, 'axes.labelsize':9, 'axes.titlesize':9,
                         'legend.fontsize':8, 'pdf.fonttype':42, 'ps.fonttype':42,
                         'axes.spines.top':False, 'axes.spines.right':False})
    blue='#28638c'; orange='#9c531b'; grey='#b9c1c7'
    fig, axs = plt.subplots(1,3, figsize=(6.65,2.55), layout='constrained')
    ax=axs[0]
    zz=np.linspace(0,1,501)
    ax.fill_between(zz,0,zz,color='#e8e9eb')
    edges=np.linspace(0,1,5)
    ax.bar(edges[:-1],edges[:-1],width=.25,align='edge',color=blue,alpha=.68,edgecolor='white',linewidth=.6)
    ax.plot(zz,zz,color='black',lw=1.2)
    ax.text(.05,.87,'Area retained: 75%',transform=ax.transAxes,fontsize=8)
    ax.set(xlim=(0,1),ylim=(0,1.06),xlabel=r'Posterior magnitude $z/a$',ylabel=r'Normalized $F(z)/a=z/a$',title='(a) Partition, $K=4$')
    ax.set_xticks([0,.25,.5,.75,1]); ax.set_yticks([0,.5,1])
    ax=axs[1]
    K=np.arange(1,21)
    ax.plot(K,1-1/K,'o',ms=3.4,color=blue)
    ax.axhline(.9,ls='--',color='.5',lw=.85)
    ax.plot(10,.9,'o',ms=5,mfc='white',mec=blue,mew=1.3)
    ax.annotate(r'$K=10$',(10,.9),xytext=(10,.62),ha='center',arrowprops={'arrowstyle':'-','lw':.65},fontsize=8)
    ax.set(xlim=(.5,20.5),ylim=(0,1.05),xlabel=r'Persistent labels $K$',ylabel='Fraction of unrestricted',title='(b) Order only')
    ax.set_xticks([1,5,10,15,20]); ax.set_yticks([0,.5,.9,1]); ax.grid(axis='y',alpha=.18)
    ax=axs[2]
    gamma=np.linspace(0,12,501)
    ax.plot(gamma,2*gamma/(2*gamma+1),color=blue,lw=1.8)
    ax.axhline(.9,ls='--',color='.5',lw=.85)
    ax.plot(4.5,.9,'o',ms=5,mfc='white',mec=blue,mew=1.3)
    ax.annotate(r'$\Gamma/r=4.5$',(4.5,.9),xytext=(6,.62),ha='center',arrowprops={'arrowstyle':'-','lw':.65},fontsize=8)
    ax.set(xlim=(0,12),ylim=(0,1.05),xlabel=r'Exit ceiling $\Gamma/r$',title='(c) Kinetics only')
    ax.set_xticks([0,3,6,9,12]); ax.set_yticks([0,.5,.9,1]); ax.grid(axis='y',alpha=.18)
    # Do not imply simultaneous attainability of the two thresholds.
    fig.savefig(args.out/'frontiers.pdf',bbox_inches='tight')
    fig.savefig(args.out/'frontiers.png',dpi=210,bbox_inches='tight')
    plt.close(fig)

    # Full bias range, zero baseline. Continuous evaluation is illustrative;
    # the step heights and maxima come from exact rational cell bounds.
    z=np.linspace(1e-10,1-1e-10,10001)
    t=np.maximum(1,2*z/(float(fmax)*(1-z*z)))
    pstar=np.minimum(.5,float(fmax)*(1-z)/(2*z))
    first=float(fmax)*z/(2*(1+float(fmax))*(1-pstar))
    fig,axs=plt.subplots(1,2,figsize=(6.65,2.9),sharey=True,layout='constrained')
    for ax,kind,title in zip(axs,('R','C'),('(a) Reciprocal jumps','(b) Charged collisions')):
        psi=(1-1/t)*np.log(t) if kind=='R' else np.maximum(0,np.log(t)-1+1/t)
        second=float(B)*z*(1-z)/((1-pstar)*(2*s+(1-z)*np.arctanh(z)+psi))
        vals=cells(kind)*1e7
        smooth=np.minimum(first,second)*1e7
        ax.stairs(vals,np.linspace(0,1,n+1),color='.55',lw=.9,fill=True,alpha=.25,label='Certified cell bounds')
        ax.plot(z,smooth,color='.15',lw=1.25,label='Analytical envelope (float)')
        ax.axhline(witnesses[kind,1.0]*1e7,color=blue,lw=1.5,label='Three-label witness')
        if kind=='C':
            ax.axhline(witnesses[kind,.99]*1e7,color=orange,ls='--',lw=1.5,label='Noisy + overhead witness')
        ax.set(xlim=(0,1),ylim=(0,5.9),xlabel=r'Two-label posterior magnitude $z$',title=title)
        ax.set_xticks([0,.25,.5,.75,1]); ax.set_yticks(np.arange(0,6)); ax.grid(axis='y',alpha=.18)
    axs[0].set_ylabel(r'Squared benefit ($10^{-7}$ units)')
    # Legend kept outside plot area to avoid obscuring the narrow margins.
    handles, labels = axs[1].get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside lower center',ncol=2,frameon=False)
    fig.savefig(args.out/'finite_budget_envelope.pdf',bbox_inches='tight')
    fig.savefig(args.out/'finite_budget_envelope.png',dpi=210,bbox_inches='tight')
    plt.close(fig)

if __name__ == '__main__':
    main()
