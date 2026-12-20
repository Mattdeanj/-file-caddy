import sys; sys.argv=['x','--']+sys.argv[1:]
exec(open('render.py').read())
