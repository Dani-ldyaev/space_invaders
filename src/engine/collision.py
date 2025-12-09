def rects_collide(a, b):
    """Simple AABB collision for objects with attributes x,y,width,height."""
    ax1 = a.x
    ay1 = a.y
    ax2 = a.x + a.width
    ay2 = a.y + a.height

    bx1 = b.x
    by1 = b.y
    bx2 = b.x + b.width
    by2 = b.y + b.height

    return not (ax2 < bx1 or ax1 > bx2 or ay2 < by1 or ay1 > by2)
