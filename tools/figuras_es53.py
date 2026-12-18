"""Figuras explicativas de ES_53. Marco y autoría: Víctor Estrada Díaz.
Textos/figuras: CC BY-NC-SA 4.0; código: HL3.
Condiciones éticas: https://estradad.es/licencia.php
Genera únicamente PNG fuente en img; no convierte ni publica documentos.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
BLUE, RED, GRAY = '#165a85', '#a32943', '#526273'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False})
LABELS = {
 'ES': {
  'title':'Cierre en fase y defecto negativo',
  'stable':'Referencia estable: cierre en fase',
  'unstable':'Estado perturbado: falta de cierre en fase',
  'x':'Fracción del recorrido de referencia',
  'y':'Amplitud esquemática',
  'note':'Ejemplo gráfico de fase: el valor de ρ no es un umbral calculado.',
  'twotitle':'Dos ondas: contribución sustractiva de fase',
  'incoming':'Segunda onda entrante',
  'confined':'Onda inicialmente confinada',
  'negative':'Contribución de fase que se busca inducir',
  'lost':'Pérdida del cierre en fase: estado inestable',
  'schema':'Esquema del planteamiento del autor · no a escala',
 },
 'EN': {
  'title':'Phase closure and a negative defect',
  'stable':'Stable reference: phase closure',
  'unstable':'Perturbed state: phase mismatch',
  'x':'Fraction of the reference path',
  'y':'Schematic amplitude',
  'note':'Phase illustration: the chosen ρ is not a calculated threshold.',
  'twotitle':'Two waves: a subtractive phase contribution',
  'incoming':'Second incoming wave',
  'confined':'Initially confined wave',
  'negative':'Phase contribution to be induced',
  'lost':'Loss of phase closure: unstable state',
  'schema':"Diagram of the author's proposal · not to scale",
 }
}

def footer(fig,text):
 fig.text(.5,.067,text,ha='center',fontsize=10,color=GRAY)
 fig.text(.5,.028,'Víctor Estrada Díaz · Einstein-VED / ES_53 · CC BY-NC-SA 4.0 · estradad.es/licencia.php',ha='center',fontsize=9,color=GRAY)

def save(fig,lang,name):
 target=ROOT/'img'/f'{lang}_53_{name}.png'
 fig.savefig(target,dpi=180,facecolor='white',metadata={'Author':'Víctor Estrada Díaz','Copyright':'CC BY-NC-SA 4.0; https://estradad.es/licencia.php','Description':'Esquema explicativo Einstein-VED / ES_53'})
 plt.close(fig)
 return target

def phase(lang):
 t=LABELS[lang];fig,axes=plt.subplots(1,2,figsize=(11.5,5.9))
 fig.subplots_adjust(left=.075,right=.975,bottom=.23,top=.74,wspace=.26)
 u=np.linspace(0,1,1001)
 for ax,n,color,title in ((axes[0],4,BLUE,t['stable']),(axes[1],3.875,RED,t['unstable'])):
  y=np.sin(2*np.pi*n*u)
  ax.plot(u,y,color=color,lw=2.1)
  ax.axhline(0,color='#c4cdd4',lw=.8)
  ax.scatter([0,1],[y[0],y[-1]],s=55,color=color,zorder=3)
  ax.set_xlim(-.025,1.025);ax.set_ylim(-1.3,1.3)
  ax.set_xticks([0,.25,.5,.75,1]);ax.set_yticks([-1,0,1])
  ax.set_xlabel(t['x'],fontsize=11);ax.set_title(title,fontsize=12,pad=35)
  formula=r'$n=4,\quad\delta\phi=0$' if n==4 else r'$n_{\mathrm{ef}}=4+\rho_s,\quad\rho_s=-1/8$'
  ax.text(.5,1.04,formula,transform=ax.transAxes,ha='center',fontsize=13,color=color)
 axes[0].set_ylabel(t['y'],fontsize=11)
 axes[1].plot([1,1],[0,np.sin(2*np.pi*3.875)],color=RED,lw=2,ls=':')
 fig.suptitle(t['title'],fontsize=21,y=.95)
 footer(fig,t['note'])
 return save(fig,lang,'cierre_fase')

def two(lang):
 t=LABELS[lang];fig,ax=plt.subplots(figsize=(11.5,6.3))
 fig.subplots_adjust(left=.025,right=.985,bottom=.15,top=.86)
 ax.set_xlim(0,11);ax.set_ylim(0,5.5);ax.axis('off')
 ax.add_patch(Circle((2.5,2.55),1.12,fill=False,lw=2.7,edgecolor=BLUE))
 ax.text(2.5,2.72,r'$L_1=4\lambda_p$',ha='center',fontsize=20,color=BLUE)
 ax.text(2.5,2.19,r'$\Phi_0=2\pi\cdot4$',ha='center',fontsize=16,color=BLUE)
 ax.text(2.5,.92,t['confined'],ha='center',fontsize=12,color=BLUE)
 ax.annotate('',xy=(1.73,3.36),xytext=(.6,4.8),arrowprops={'arrowstyle':'-|>','lw':2.8,'color':RED})
 ax.text(.25,5.05,t['incoming'],ha='left',fontsize=13,color=RED)
 ax.scatter([1.73],[3.36],s=50,color=RED,zorder=4)
 def box(x,y,w,h,color):
  ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.12',edgecolor=color,facecolor='#f6f8fa',lw=1.5))
 box(5,3.15,5.45,1.3,RED)
 ax.text(7.725,4.12,t['negative'],ha='center',fontsize=12,color=RED)
 ax.text(7.725,3.58,r'$\delta\phi_s<0,\quad\rho_s=\delta\phi_s/(2\pi)<0$',ha='center',fontsize=18,color=RED)
 box(5,.55,5.45,1.55,BLUE)
 ax.text(7.725,1.58,r'$n_{\mathrm{ef}}=4+\rho_s<4$',ha='center',fontsize=21,color=BLUE)
 ax.text(7.725,.94,t['lost'],ha='center',fontsize=12,color=BLUE)
 ax.annotate('',xy=(4.82,3.73),xytext=(3.72,2.75),arrowprops={'arrowstyle':'-|>','lw':1.8,'color':GRAY})
 ax.annotate('',xy=(7.725,2.28),xytext=(7.725,2.98),arrowprops={'arrowstyle':'-|>','lw':1.8,'color':GRAY})
 fig.suptitle(t['twotitle'],fontsize=21,y=.96)
 footer(fig,t['schema'])
 return save(fig,lang,'dos_ondas')

if __name__=='__main__':
 for lang in LABELS:
  for make in (phase,two):print(make(lang))
