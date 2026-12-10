import sys

def luminance(hex_color):
    r, g, b = (int(hex_color[i:i+2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

fg, bg = sys.argv[1], sys.argv[2]
l1, l2 = sorted((luminance(fg), luminance(bg)), reverse=True)
ratio = (l1 + 0.05) / (l2 + 0.05)
print(f"{ratio:.2f}", "OK" if ratio >= 4.5 else "LOW")
