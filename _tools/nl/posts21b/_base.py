import runpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'posts21'))
def old(name):
    here=os.getcwd(); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    s=runpy.run_path(f'posts21/{name}.py'); os.chdir(here); return s
