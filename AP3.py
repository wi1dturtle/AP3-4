import numpy as np
import matplotlib.pyplot as plt


def fun_one(x):
    return np.sin(2*x)+0.5*(x**2)

def exact_derivative(x):
    return 2*np.cos(2*x)+x

def forward_derivative(fun,x,h):
    return (fun(x+h)-fun(x))/h

def backward_derivative(fun,x,h):
    return (fun(x)-fun(x-h))/h

def central_derivative(fun,x,h):
    return (fun(x+h)-fun(x-h))/(2*h)

def draw_tangent_normal_line(fun,x,h):
    k_f=forward_derivative(fun,x,h)
    k_b=backward_derivative(fun,x,h)
    k_c=central_derivative(fun,x,h)
    k=exact_derivative(x)

    print(f"exact derivative: {k} forward_derivative: {k_f} backward_derivative {k_b} "
          f"central derivative: {k_c}")

    print(f"forward_error: {abs(k_f-k)} backward_error{abs(k_b-k)} central_error {abs(k_c-k)}")

    x_values = np.linspace(x-5, x+5, 400)
    y_values = fun(x_values)
    plt.plot(x_values, y_values, label="function")

    x_tangent = np.linspace(x - 2, x+2, 100)
    y = fun(x)

    plt.plot(x_tangent, y + k_f*(x_tangent - x), '--', label='Forward')
    plt.plot(x_tangent, y + k_b*(x_tangent - x), '--', label='Backward')
    plt.plot(x_tangent, y + k_c*(x_tangent - x), '--', label='Central')
    plt.plot(x_tangent, y + k*(x_tangent - x), '-', label='Exact', linewidth=2)

    x_normal = np.linspace(x - 2, x, 100)
    plt.plot(x_normal, y - k_f*(x_normal - x), '--', label='Forward_N')
    plt.plot(x_normal, y - k_b*(x_normal - x), '--', label='Backward_N')
    plt.plot(x_normal, y - k_c*(x_normal - x), '--', label='Central_N')
    plt.plot(x_normal, y - k*(x_normal - x), '-', label='Exact_N', linewidth=2)

    plt.title("Plot of tangents")
    plt.xlabel("x-axis")
    plt.ylabel("y-axis")
    plt.legend()
    plt.grid(True)
    plt.show()


draw_tangent_normal_line(fun_one,3,0.5)


def fun_two(x,y):
    return np.sin(x)*np.cos(y)+0.1*(x**2)-0.2*y

def exact_derivative_x(x,y):
    return np.cos(x)*np.cos(y)+0.2*x
def exact_derivative_y(x,y):
    return -np.sin(x)*np.sin(y)-0.2

def forward_derivative_2(fun,x,y,h,b):
    if b==0: return (fun(x + h, y) - fun(x, y))/h
    else : return (fun(x,y+h)-fun(x,y))/h

def backward_derivative_2(fun,x,y,h,b):
    if b==0: return (fun(x, y) - fun(x - h, y))/h
    else : return (fun(x,y)-fun(x,y-h))/h

def central_derivative_2(fun,x,y,h,b):
    if b==0: return (fun(x + h, y) - fun(x - h, y))/(2 * h)
    else : return (fun(x,y+h)-fun(x,y-h))/(2*h)

def draw_tangent_normal_plane(fun,x,y,h):

    x_values = np.linspace(-5, 5, 100)
    y_values = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x_values, y_values)

    Z = fun(X, Y)

    # Create a 3D plot
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    fxy = fun(x, y)

    ax.scatter(x, y, fxy, color='r', s=60, label='Tangent point')
    # Plot the surface
    ax.plot_surface(X, Y, Z, cmap='viridis')

    # Compute derivatives using forward finite differences
    fx = forward_derivative_2(fun, x, y, h, b=0)
    fy = forward_derivative_2(fun, x, y, h, b=1)
    print(f"forward derivatives (x,y: {fx,fy}")

    # Equation of tangent plane:
    # z = f(x0, y0) + fx*(X - x0) + fy*(Y - y0)
    Z_tangent = fxy + fx * (X - x) + fy * (Y - y)
    ax.plot_surface(X, Y, Z_tangent, color='orange', alpha=0.6)

    # Compute derivatives using backward finite differences
    fx = backward_derivative_2(fun, x, y, h, b=0)
    fy = backward_derivative_2(fun, x, y, h, b=1)
    print(f"backward derivatives (x,y: {fx,fy}")

    # Equation of tangent plane:
    # z = f(x0, y0) + fx*(X - x0) + fy*(Y - y0)
    Z_tangent = fxy + fx * (X - x) + fy * (Y - y)
    ax.plot_surface(X, Y, Z_tangent, color='blue', alpha=0.6)

    # Compute derivatives using central finite differences
    fx = central_derivative_2(fun, x, y, h, b=0)
    fy = central_derivative_2(fun, x, y, h, b=1)
    print(f"central derivatives (x,y: {fx,fy}")

    # Equation of tangent plane:
    # z = f(x0, y0) + fx*(X - x0) + fy*(Y - y0)
    Z_tangent = fxy + fx * (X - x) + fy * (Y - y)
    ax.plot_surface(X, Y, Z_tangent, color='yellow', alpha=0.6)

    # Compute derivatives using exact finite differences
    fx = exact_derivative_x(x, y)
    fy = exact_derivative_y(x, y)
    print(f"exact derivatives (x,y: {fx,fy}")

    # Equation of tangent plane:
    # z = f(x0, y0) + fx*(X - x0) + fy*(Y - y0)
    Z_tangent = fxy + fx * (X - x) + fy * (Y - y)
    ax.plot_surface(X, Y, Z_tangent, color='green', alpha=0.6)


    ax.set_xlabel('X-axis')
    ax.set_ylabel('Y-axis')
    ax.set_zlabel('Z-axis')

    plt.show()


draw_tangent_normal_plane(fun_two,3,3,0.5)

