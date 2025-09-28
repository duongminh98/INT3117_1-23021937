def shipping_rates(distance, weight, membership_tier):
    try:
        d = float(distance)
        if d < 1 or d > 1000:
            raise ValueError("invalid")
    except (TypeError, ValueError):
        raise ValueError("invalid")
    try:
        w = round(float(weight), 1)
        if w < 0.1 or w > 100.0:
            raise ValueError("invalid")
    except (TypeError, ValueError):
        raise ValueError("invalid")
    try:
        m = str(membership_tier).strip()
        disc_map = {"Basic": 0.0, "Silver": 0.10, "Gold": 0.20}
        if m not in disc_map:
            raise ValueError("invalid")
        discount = disc_map[m]
    except (TypeError, ValueError, AttributeError):
        raise ValueError("invalid")
    if w <= 1.0 and d <= 50:
        base = 500
    elif w <= 1.0:  
        base = 1000
    elif d <= 50:   
        base = 2000
    else:           
        base = 3000
    
    return int(round(base * (1.0 - discount)))
