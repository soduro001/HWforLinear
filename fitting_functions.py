def linear(m,x,b):
    y=(m*x)+b
    return y
def slope_units(x_units,y_units):
    x_stripped=x_units.rstrip("s")
    y_stripped=y_units.rstrip("s")
    s_u=y_stripped+"/"+x_stripped
    return s_u
def print_equation(m,b,x_units,y_units):
    m_units=slope_units(x_units,y_units)#eg,"mm/sec"
    print("The equation of the line is:y="+str(m)+"("+slope_units(x_units,y_units)+")"+" x +"+str(b)+y_units)
