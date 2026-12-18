"""Core logic for ARA 1658 (stdlib only, offline)."""

def compute(d):
    p=float(d.get("protein_g",12)); c=float(d.get("carbs_g",45)); f=float(d.get("fat_g",9))
    fiber=float(d.get("fiber_g",6)); sodium=float(d.get("sodium_mg",480)); serving=float(d.get("serving_g",100))
    if min(p,c,f,fiber,sodium)<0 or serving<=0: raise ValueError("invalid input")
    kcal=p*4+c*4+f*9; per100=100/serving
    return {"serving_g":serving,"kcal":round(kcal,1),"kcal_per_100g":round(kcal*per100,1),
      "protein_kcal_percent":round(100*p*4/kcal,1) if kcal else 0,
      "carbs_kcal_percent":round(100*c*4/kcal,1) if kcal else 0,
      "fat_kcal_percent":round(100*f*9/kcal,1) if kcal else 0,
      "fiber_g_per_100g":round(fiber*per100,2),"sodium_mg_per_100g":round(sodium*per100,1),
      "fiber_density_g_per_100kcal":round(100*fiber/kcal,2) if kcal else 0,
      "sodium_mg_per_100kcal":round(100*sodium/kcal,1) if kcal else 0,
      "reading":"high fiber" if fiber*per100>=6 else "source of fiber" if fiber*per100>=3 else "low fiber"}

DEMO={'protein_g': 12, 'carbs_g': 45, 'fat_g': 9, 'fiber_g': 6, 'sodium_mg': 480, 'serving_g': 100}
SERIES=[('Protein kcal', 48), ('Carbs kcal', 180), ('Fat kcal', 81), ('Fiber g x10', 60)]
