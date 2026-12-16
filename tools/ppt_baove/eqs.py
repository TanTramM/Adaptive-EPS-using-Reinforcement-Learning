import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['mathtext.fontset']='stix'
EQ={
'balance': r'$T_s = T_r - T_a$',
'col': r'$J_{col}\,\ddot\theta_2 = T_s + T_a - T_r - C_{col}\,\dot\theta_2 - T_f\,\tanh(c\,\dot\theta_2)$',
'ts': r'$T_s = K\,(\theta_1-\theta_2)$',
'mf': r'$F_y = D\,\sin\{C\arctan[B\alpha - E(B\alpha-\arctan B\alpha)]\},\quad D=\mu F_z$',
'tp': r'$t_p=\max\left(0,\; t_0-\dfrac{t_0\,C_{\alpha f}\,|\tan\alpha_f|}{3\,\mu\,F_{zf}}\right)$',
'tr': r'$T_r=\dfrac{(e_c+t_p)\,F_{yf}}{n_{st}}$',
'body': r'$a_y=\dfrac{F_{yf}+F_{yr}}{m},\quad \dot\beta=\dfrac{a_y}{v}-\gamma,\quad I_z\dot\gamma=l_fF_{yf}-l_rF_{yr}$',
'ay': r'$a_y=(F_{yf}+F_{yr})/m$',
'beta': r'$\dot\beta=a_y/v-\gamma$',
'gam': r'$I_z\dot\gamma=l_fF_{yf}-l_rF_{yr}$',
'Rg1': r'$R_g=100\,\dfrac{\mathrm{RMS}_g(e_T)}{\mathrm{mean}_g|T_{ref}|}$',
'R': r'$R=\left[\prod_g \max(R_g,1)\right]^{1/3}$',
'motor': r'$\tau_m\dot T_a + T_a = T_{a,lim}$',
'sensor': r'$y_m=\Delta\cdot\mathrm{round}\left(\dfrac{x(t_k)+n_k}{\Delta}\right)$',
'tref': r'$T_{ref}=\mathrm{sgn}(a_y)\,\hat T(v,|a_y|),\qquad e_T=T_s-T_{ref}$',
'tamax': r'$T_{a,max}(v)=\max_{0\leq a_y\leq a_{y,lim}}\left[T_r(v,a_y,0.8)-T_{ref}\right]+T_f$',
'cal': r'$T_{s,cal}=T_{ref},\qquad T_{a,cal}=T_r(v,a_y,0.8)-T_{ref}$',
'cap': r'$\bar M_k=\max\left(0,\;\min\left(T_{a,cal,k},\;\bar M_{k-1}+K_{max}\,\Delta T_{s,k}\right)\right)$',
'leadlag': r'$\tau_{out}\,\dot y + y = \tau_{in}\,\dot x + x$',
'static': r'$\Delta e_T=\Delta T_s=\dfrac{\Delta T_r}{1+\bar s},\qquad 0\leq\bar s\leq K_{max}$',
'pid': r'$u_P=K_p e_T,\quad u_I=\int (K_i e_T+K_{aw}\Delta T_a)\,d\tau,\quad u_D=K_d\,\dot T_{s,f}$',
'kaw': r'$K_{aw}=1/\sqrt{T_i T_d},\qquad \tau_f=T_d/N$',
'mappid': r'$T_{a,cmd}=u_{map}+u_{PID}$',
'uss': r'$u_{PID,ss}=T_r(v,a_y,\mu)-T_{ref}-M(v,T_{ref})$',
'uss2': r'$u_{PID,ss}=T_r(\mu)-T_r(0.8)$',
'Rg': r'$R_g=100\,\dfrac{\mathrm{RMS}_g(e_T)}{\mathrm{mean}_g|T_{ref}|},\qquad R=\left[\prod_g \max(R_g,1)\right]^{1/3}$',
'S': r'$S=\mathrm{RMS}\left(T_a-T_{a,LP}\right),\quad f_c=5\ \mathrm{Hz}$',
'erel': r'$e_{rel,max}=\max_{q}\,\max_{w}\,\dfrac{|\mathrm{mean}_w(e_T)|}{\mathrm{mean}_w|T_{ref}|}\leq 10\%$',
'rho': r'$\rho_{gain}=\dfrac{R_{gain}}{R_{nom}}\leq 2,\qquad \rho_{delay}=\dfrac{R_{delay}}{R_{nom}}\leq 2$',
'J': r'$J=\bar R\cdot\bar S\ \rightarrow\ \min$',
'erms': r'$E_{RMS}=\sqrt{\mathrm{mean}\,(e_T^2)}$',
'epsw': r'$\epsilon_w=100\,\mathrm{sgn}(\overline{T_{ref}})\dfrac{\mathrm{mean}_w(e_T)}{\mathrm{mean}_w|T_{ref}|}$',
'delta': r'$\Delta(A,B)=100\,\dfrac{E_A-E_B}{E_B}$',
}
for k,e in EQ.items():
    fig=plt.figure(figsize=(0.01,0.01))
    fig.text(0,0,e,fontsize=22,color='#1E2B37')
    fig.savefig(f'/tmp/ppt/eq/{k}.png',dpi=300,transparent=True,bbox_inches='tight',pad_inches=0.04)
    plt.close(fig)
print('done')
