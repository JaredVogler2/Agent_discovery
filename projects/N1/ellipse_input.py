from simulate import experiment
from study import write

if __name__=='__main__':
    write('ellipse_raw.csv','scene sources separation delay anisotropic bearing axis shift seconds',
          experiment(7802027,400,50))
