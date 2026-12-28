"""Contains modified Copernicus Sentinel data 2021."""
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import csv,numpy as np

fig,axes=plt.subplots(1,3,figsize=(12,5),layout='constrained')
for ax,site,title in zip(axes,['valley','iowa','sierra'],['California valley','Iowa','Sierra Nevada']):
    grid=np.full((20,20),np.nan)
    with open(site+'-cells.csv') as src:
        for r in csv.DictReader(src):
            if r['mode']=='base' and r['width_m']=='400':
                j=[float(r[t+'_F'])-float(r[t+'_C']) for t in ('jul','sep')]
                grid[int(r['row'])//20,int(r['col'])//20]=j[1]-j[0]
    cm=plt.get_cmap('RdBu').copy()
    cm.set_bad('#d3d3d3')
    im=ax.imshow(grid,vmin=-.05,vmax=.05,cmap=cm,extent=(0,8,0,8),interpolation='none')
    ax.set_title(title,pad=10)
    ax.set_xticks([0,2,4,6,8])
    ax.set_yticks([0,2,4,6,8])
    ax.set_xlabel('Easting from left edge (km)')
axes[0].set_ylabel('Northing from lower edge (km)')
fig.colorbar(im,ax=axes,orientation='horizontal',fraction=.08,pad=.04,
             label='September minus July change at fine scale, less change from mean spectra',extend='both')
fig.suptitle('Sensitivity of seasonal FAPAR proxy to averaging order  •  400 m cells',fontsize=15)
fig.savefig('figure.png',dpi=145)
