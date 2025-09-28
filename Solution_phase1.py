def shipping_rates(distance, weight, membership_tier):
    d = distance  
    w = weight    
    disc_map = {"Basic": 0.0, "Silver": 0.10, "Gold": 0.20}
    discount = disc_map[membership_tier] 
    
    if w <= 1.0 and d <= 50:
        base = 500
    elif w <= 1.0:  
        base = 1000
    elif d <= 50:   
        base = 2000
    else:           
        base = 3000
    
    return int(round(base * (1.0)))
