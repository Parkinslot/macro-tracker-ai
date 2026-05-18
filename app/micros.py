def empty_micros():
    return {
        "magnesium_mg": 0,
        "zinc_mg": 0,
        "vitamin_d_iu": 0,
        "omega3_g": 0,
        "vitamin_c_mg": 0,
        "potassium_mg": 0,
        "selenium_mcg": 0,
        "b1_mg": 0,
        "b2_mg": 0,
        "b3_mg": 0,
        "b6_mg": 0,
        "b12_mcg": 0,
    }
MICRO_GOALS = { "magnesium_mg": {"label": "Magnesio", "goal": 400, "unit": "mg"}, "zinc_mg": {"label": "Zinc", "goal": 15, "unit": "mg"}, "vitamin_d_iu": {"label": "Vitamina D3", "goal": 2000, "unit": "UI"}, "omega3_g": {"label": "Omega-3", "goal": 2, "unit": "g"}, "vitamin_c_mg": {"label": "Vitamina C", "goal": 200, "unit": "mg"}, "potassium_mg": {"label": "Potasio", "goal": 3500, "unit": "mg"}, "selenium_mcg": {"label": "Selenio", "goal": 100, "unit": "mcg"}, "b1_mg": {"label": "Vitamina B1", "goal": 1.2, "unit": "mg"}, "b2_mg": {"label": "Vitamina B2", "goal": 1.3, "unit": "mg"}, "b3_mg": {"label": "Vitamina B3", "goal": 16, "unit": "mg"}, "b6_mg": {"label": "Vitamina B6", "goal": 1.7, "unit": "mg"}, "b12_mcg": {"label": "Vitamina B12", "goal": 2.4, "unit": "mcg"}, }

MICROS = {
    "huevo": {
    "magnesium_mg": 12,
    "zinc_mg": 1.3,
    "vitamin_d_iu": 87,
    "omega3_g": 0.05,
    "vitamin_c_mg": 0,
    "potassium_mg": 126,
    "selenium_mcg": 30.7,
    "b1_mg": 0.04,
    "b2_mg": 0.45,
    "b3_mg": 0.08,
    "b6_mg": 0.17,
    "b12_mcg": 1.1,
},
    "atun": {"magnesium_mg": 50, "zinc_mg": 0.8, "vitamin_d_iu": 269, "omega3_g": 0.3, "vitamin_c_mg": 0, "potassium_mg": 252, "selenium_mcg": 80, "b1_mg": 0.02, "b2_mg": 0.12, "b3_mg": 18.8, "b6_mg": 0.9, "b12_mcg": 2.5},
"merluza": {"magnesium_mg": 25, "zinc_mg": 0.4, "vitamin_d_iu": 40, "omega3_g": 0.2, "vitamin_c_mg": 0, "potassium_mg": 340, "selenium_mcg": 36, "b1_mg": 0.05, "b2_mg": 0.08, "b3_mg": 3.0, "b6_mg": 0.2, "b12_mcg": 1.5},
"cerdo": {"magnesium_mg": 27, "zinc_mg": 2.4, "vitamin_d_iu": 21, "omega3_g": 0.06, "vitamin_c_mg": 0, "potassium_mg": 423, "selenium_mcg": 35, "b1_mg": 0.8, "b2_mg": 0.25, "b3_mg": 6.0, "b6_mg": 0.5, "b12_mcg": 0.7},
"jamon": {"magnesium_mg": 20, "zinc_mg": 2.1, "vitamin_d_iu": 20, "omega3_g": 0.04, "vitamin_c_mg": 0, "potassium_mg": 287, "selenium_mcg": 20, "b1_mg": 0.6, "b2_mg": 0.2, "b3_mg": 4.0, "b6_mg": 0.3, "b12_mcg": 0.6},
"pavo": {"magnesium_mg": 30, "zinc_mg": 1.5, "vitamin_d_iu": 6, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 239, "selenium_mcg": 30, "b1_mg": 0.06, "b2_mg": 0.19, "b3_mg": 7.5, "b6_mg": 0.6, "b12_mcg": 0.8},
"chorizo": {"magnesium_mg": 18, "zinc_mg": 2.7, "vitamin_d_iu": 25, "omega3_g": 0.05, "vitamin_c_mg": 0, "potassium_mg": 250, "selenium_mcg": 20, "b1_mg": 0.3, "b2_mg": 0.2, "b3_mg": 4.5, "b6_mg": 0.2, "b12_mcg": 1.2},
"morcilla": {"magnesium_mg": 16, "zinc_mg": 2.0, "vitamin_d_iu": 10, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 170, "selenium_mcg": 15, "b1_mg": 0.1, "b2_mg": 0.2, "b3_mg": 2.0, "b6_mg": 0.15, "b12_mcg": 1.0},
"salchicha": {"magnesium_mg": 14, "zinc_mg": 1.8, "vitamin_d_iu": 18, "omega3_g": 0.04, "vitamin_c_mg": 0, "potassium_mg": 180, "selenium_mcg": 18, "b1_mg": 0.25, "b2_mg": 0.15, "b3_mg": 3.5, "b6_mg": 0.15, "b12_mcg": 1.0},
"hamburguesa_medallon": {"magnesium_mg": 20, "zinc_mg": 4.8, "vitamin_d_iu": 4, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 280, "selenium_mcg": 18, "b1_mg": 0.05, "b2_mg": 0.18, "b3_mg": 5.0, "b6_mg": 0.35, "b12_mcg": 2.0},

"leche": {"magnesium_mg": 10, "zinc_mg": 0.4, "vitamin_d_iu": 49, "omega3_g": 0.02, "vitamin_c_mg": 0, "potassium_mg": 150, "selenium_mcg": 3.7, "b1_mg": 0.04, "b2_mg": 0.18, "b3_mg": 0.1, "b6_mg": 0.04, "b12_mcg": 0.5},
"leche_descremada": {"magnesium_mg": 11, "zinc_mg": 0.4, "vitamin_d_iu": 49, "omega3_g": 0.01, "vitamin_c_mg": 0, "potassium_mg": 156, "selenium_mcg": 3.3, "b1_mg": 0.04, "b2_mg": 0.18, "b3_mg": 0.1, "b6_mg": 0.04, "b12_mcg": 0.5},
"yogur": {"magnesium_mg": 12, "zinc_mg": 0.6, "vitamin_d_iu": 0, "omega3_g": 0.02, "vitamin_c_mg": 0.5, "potassium_mg": 155, "selenium_mcg": 3.3, "b1_mg": 0.03, "b2_mg": 0.22, "b3_mg": 0.1, "b6_mg": 0.05, "b12_mcg": 0.6},
"yogur_griego": {"magnesium_mg": 11, "zinc_mg": 0.5, "vitamin_d_iu": 0, "omega3_g": 0.02, "vitamin_c_mg": 0, "potassium_mg": 141, "selenium_mcg": 9.7, "b1_mg": 0.04, "b2_mg": 0.28, "b3_mg": 0.2, "b6_mg": 0.06, "b12_mcg": 0.75},
"queso": {"magnesium_mg": 28, "zinc_mg": 3.0, "vitamin_d_iu": 24, "omega3_g": 0.05, "vitamin_c_mg": 0, "potassium_mg": 98, "selenium_mcg": 14.5, "b1_mg": 0.03, "b2_mg": 0.4, "b3_mg": 0.1, "b6_mg": 0.08, "b12_mcg": 1.5},
"queso_crema": {"magnesium_mg": 9, "zinc_mg": 0.5, "vitamin_d_iu": 25, "omega3_g": 0.04, "vitamin_c_mg": 0, "potassium_mg": 132, "selenium_mcg": 2.4, "b1_mg": 0.02, "b2_mg": 0.13, "b3_mg": 0.1, "b6_mg": 0.04, "b12_mcg": 0.3},
"ricota": {"magnesium_mg": 11, "zinc_mg": 1.3, "vitamin_d_iu": 10, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 105, "selenium_mcg": 14.5, "b1_mg": 0.02, "b2_mg": 0.19, "b3_mg": 0.1, "b6_mg": 0.04, "b12_mcg": 0.3},
"manteca": {"magnesium_mg": 2, "zinc_mg": 0.1, "vitamin_d_iu": 60, "omega3_g": 0.3, "vitamin_c_mg": 0, "potassium_mg": 24, "selenium_mcg": 1.0, "b1_mg": 0.01, "b2_mg": 0.03, "b3_mg": 0, "b6_mg": 0, "b12_mcg": 0.2},
"crema": {"magnesium_mg": 7, "zinc_mg": 0.3, "vitamin_d_iu": 40, "omega3_g": 0.15, "vitamin_c_mg": 0.6, "potassium_mg": 75, "selenium_mcg": 2.0, "b1_mg": 0.02, "b2_mg": 0.11, "b3_mg": 0.05, "b6_mg": 0.03, "b12_mcg": 0.2},

"banana": {"magnesium_mg": 27, "zinc_mg": 0.2, "vitamin_d_iu": 0, "omega3_g": 0.03, "vitamin_c_mg": 8.7, "potassium_mg": 358, "selenium_mcg": 1.0, "b1_mg": 0.03, "b2_mg": 0.07, "b3_mg": 0.67, "b6_mg": 0.4, "b12_mcg": 0},
"manzana": {"magnesium_mg": 5, "zinc_mg": 0.04, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 4.6, "potassium_mg": 107, "selenium_mcg": 0, "b1_mg": 0.02, "b2_mg": 0.03, "b3_mg": 0.09, "b6_mg": 0.04, "b12_mcg": 0},
"naranja": {"magnesium_mg": 10, "zinc_mg": 0.07, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 53, "potassium_mg": 181, "selenium_mcg": 0.5, "b1_mg": 0.09, "b2_mg": 0.04, "b3_mg": 0.28, "b6_mg": 0.06, "b12_mcg": 0},
"mandarina": {"magnesium_mg": 12, "zinc_mg": 0.07, "vitamin_d_iu": 0, "omega3_g": 0.02, "vitamin_c_mg": 27, "potassium_mg": 166, "selenium_mcg": 0.1, "b1_mg": 0.06, "b2_mg": 0.04, "b3_mg": 0.38, "b6_mg": 0.08, "b12_mcg": 0},
"pera": {"magnesium_mg": 7, "zinc_mg": 0.1, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 4.3, "potassium_mg": 116, "selenium_mcg": 0.1, "b1_mg": 0.01, "b2_mg": 0.03, "b3_mg": 0.16, "b6_mg": 0.03, "b12_mcg": 0},
"frutilla": {"magnesium_mg": 13, "zinc_mg": 0.14, "vitamin_d_iu": 0, "omega3_g": 0.06, "vitamin_c_mg": 59, "potassium_mg": 153, "selenium_mcg": 0.4, "b1_mg": 0.02, "b2_mg": 0.02, "b3_mg": 0.39, "b6_mg": 0.05, "b12_mcg": 0},
"uva": {"magnesium_mg": 7, "zinc_mg": 0.07, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 10.8, "potassium_mg": 191, "selenium_mcg": 0.1, "b1_mg": 0.07, "b2_mg": 0.07, "b3_mg": 0.19, "b6_mg": 0.09, "b12_mcg": 0},
"sandia": {"magnesium_mg": 10, "zinc_mg": 0.1, "vitamin_d_iu": 0, "omega3_g": 0.02, "vitamin_c_mg": 8.1, "potassium_mg": 112, "selenium_mcg": 0.4, "b1_mg": 0.03, "b2_mg": 0.02, "b3_mg": 0.18, "b6_mg": 0.05, "b12_mcg": 0},
"melon": {"magnesium_mg": 12, "zinc_mg": 0.18, "vitamin_d_iu": 0, "omega3_g": 0.04, "vitamin_c_mg": 36.7, "potassium_mg": 267, "selenium_mcg": 0.4, "b1_mg": 0.04, "b2_mg": 0.02, "b3_mg": 0.73, "b6_mg": 0.07, "b12_mcg": 0},
"palta": {"magnesium_mg": 29, "zinc_mg": 0.6, "vitamin_d_iu": 0, "omega3_g": 0.11, "vitamin_c_mg": 10, "potassium_mg": 485, "selenium_mcg": 0.4, "b1_mg": 0.07, "b2_mg": 0.13, "b3_mg": 1.74, "b6_mg": 0.26, "b12_mcg": 0},

"tomate": {"magnesium_mg": 11, "zinc_mg": 0.17, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 13.7, "potassium_mg": 237, "selenium_mcg": 0, "b1_mg": 0.04, "b2_mg": 0.02, "b3_mg": 0.59, "b6_mg": 0.08, "b12_mcg": 0},
"lechuga": {"magnesium_mg": 13, "zinc_mg": 0.2, "vitamin_d_iu": 0, "omega3_g": 0.06, "vitamin_c_mg": 9.2, "potassium_mg": 194, "selenium_mcg": 0.6, "b1_mg": 0.07, "b2_mg": 0.08, "b3_mg": 0.38, "b6_mg": 0.09, "b12_mcg": 0},
"cebolla": {"magnesium_mg": 10, "zinc_mg": 0.17, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 7.4, "potassium_mg": 146, "selenium_mcg": 0.5, "b1_mg": 0.05, "b2_mg": 0.03, "b3_mg": 0.12, "b6_mg": 0.12, "b12_mcg": 0},
"zanahoria": {"magnesium_mg": 12, "zinc_mg": 0.24, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 5.9, "potassium_mg": 320, "selenium_mcg": 0.1, "b1_mg": 0.07, "b2_mg": 0.06, "b3_mg": 0.98, "b6_mg": 0.14, "b12_mcg": 0},
"brocoli": {"magnesium_mg": 21, "zinc_mg": 0.4, "vitamin_d_iu": 0, "omega3_g": 0.13, "vitamin_c_mg": 89, "potassium_mg": 316, "selenium_mcg": 2.5, "b1_mg": 0.07, "b2_mg": 0.12, "b3_mg": 0.64, "b6_mg": 0.18, "b12_mcg": 0},
"zapallo": {"magnesium_mg": 12, "zinc_mg": 0.32, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 9, "potassium_mg": 340, "selenium_mcg": 0.3, "b1_mg": 0.05, "b2_mg": 0.11, "b3_mg": 0.6, "b6_mg": 0.06, "b12_mcg": 0},
"zapallito": {"magnesium_mg": 18, "zinc_mg": 0.3, "vitamin_d_iu": 0, "omega3_g": 0.05, "vitamin_c_mg": 17.9, "potassium_mg": 261, "selenium_mcg": 0.2, "b1_mg": 0.05, "b2_mg": 0.09, "b3_mg": 0.45, "b6_mg": 0.16, "b12_mcg": 0},
"morron": {"magnesium_mg": 12, "zinc_mg": 0.25, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 80, "potassium_mg": 211, "selenium_mcg": 0.1, "b1_mg": 0.05, "b2_mg": 0.03, "b3_mg": 0.98, "b6_mg": 0.29, "b12_mcg": 0},
"pepino": {"magnesium_mg": 13, "zinc_mg": 0.2, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 2.8, "potassium_mg": 147, "selenium_mcg": 0.3, "b1_mg": 0.03, "b2_mg": 0.03, "b3_mg": 0.1, "b6_mg": 0.04, "b12_mcg": 0},
"espinaca": {"magnesium_mg": 79, "zinc_mg": 0.5, "vitamin_d_iu": 0, "omega3_g": 0.14, "vitamin_c_mg": 28, "potassium_mg": 558, "selenium_mcg": 1.0, "b1_mg": 0.08, "b2_mg": 0.19, "b3_mg": 0.72, "b6_mg": 0.2, "b12_mcg": 0},

"lentejas": {"magnesium_mg": 36, "zinc_mg": 1.3, "vitamin_d_iu": 0, "omega3_g": 0.04, "vitamin_c_mg": 1.5, "potassium_mg": 369, "selenium_mcg": 2.8, "b1_mg": 0.17, "b2_mg": 0.07, "b3_mg": 1.1, "b6_mg": 0.18, "b12_mcg": 0},
"garbanzos": {"magnesium_mg": 48, "zinc_mg": 1.5, "vitamin_d_iu": 0, "omega3_g": 0.04, "vitamin_c_mg": 1.3, "potassium_mg": 291, "selenium_mcg": 3.7, "b1_mg": 0.12, "b2_mg": 0.06, "b3_mg": 0.5, "b6_mg": 0.14, "b12_mcg": 0},
"porotos": {"magnesium_mg": 45, "zinc_mg": 1.0, "vitamin_d_iu": 0, "omega3_g": 0.1, "vitamin_c_mg": 1.2, "potassium_mg": 405, "selenium_mcg": 1.2, "b1_mg": 0.16, "b2_mg": 0.06, "b3_mg": 0.6, "b6_mg": 0.12, "b12_mcg": 0},
"arvejas": {"magnesium_mg": 33, "zinc_mg": 1.2, "vitamin_d_iu": 0, "omega3_g": 0.04, "vitamin_c_mg": 40, "potassium_mg": 244, "selenium_mcg": 1.8, "b1_mg": 0.27, "b2_mg": 0.13, "b3_mg": 2.1, "b6_mg": 0.17, "b12_mcg": 0},
"soja": {"magnesium_mg": 65, "zinc_mg": 1.0, "vitamin_d_iu": 0, "omega3_g": 0.6, "vitamin_c_mg": 6, "potassium_mg": 515, "selenium_mcg": 7.3, "b1_mg": 0.16, "b2_mg": 0.18, "b3_mg": 0.6, "b6_mg": 0.23, "b12_mcg": 0},

"almendras": {"magnesium_mg": 270, "zinc_mg": 3.1, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 0, "potassium_mg": 733, "selenium_mcg": 4.1, "b1_mg": 0.2, "b2_mg": 1.1, "b3_mg": 3.6, "b6_mg": 0.14, "b12_mcg": 0},
"nueces": {"magnesium_mg": 158, "zinc_mg": 3.1, "vitamin_d_iu": 0, "omega3_g": 9.0, "vitamin_c_mg": 1.3, "potassium_mg": 441, "selenium_mcg": 4.9, "b1_mg": 0.34, "b2_mg": 0.15, "b3_mg": 1.1, "b6_mg": 0.54, "b12_mcg": 0},
"mani": {"magnesium_mg": 168, "zinc_mg": 3.3, "vitamin_d_iu": 0, "omega3_g": 0.0, "vitamin_c_mg": 0, "potassium_mg": 705, "selenium_mcg": 7.2, "b1_mg": 0.64, "b2_mg": 0.14, "b3_mg": 12.1, "b6_mg": 0.35, "b12_mcg": 0},
"castanas": {"magnesium_mg": 33, "zinc_mg": 0.5, "vitamin_d_iu": 0, "omega3_g": 0.09, "vitamin_c_mg": 43, "potassium_mg": 518, "selenium_mcg": 1.2, "b1_mg": 0.24, "b2_mg": 0.17, "b3_mg": 1.1, "b6_mg": 0.35, "b12_mcg": 0},
"chia": {"magnesium_mg": 335, "zinc_mg": 4.6, "vitamin_d_iu": 0, "omega3_g": 17.8, "vitamin_c_mg": 1.6, "potassium_mg": 407, "selenium_mcg": 55, "b1_mg": 0.62, "b2_mg": 0.17, "b3_mg": 8.8, "b6_mg": 0.14, "b12_mcg": 0},
"lino": {"magnesium_mg": 392, "zinc_mg": 4.3, "vitamin_d_iu": 0, "omega3_g": 22.8, "vitamin_c_mg": 0.6, "potassium_mg": 813, "selenium_mcg": 25.4, "b1_mg": 1.64, "b2_mg": 0.16, "b3_mg": 3.1, "b6_mg": 0.47, "b12_mcg": 0},
"girasol": {"magnesium_mg": 325, "zinc_mg": 5.0, "vitamin_d_iu": 0, "omega3_g": 0.07, "vitamin_c_mg": 1.4, "potassium_mg": 645, "selenium_mcg": 53, "b1_mg": 1.48, "b2_mg": 0.36, "b3_mg": 8.3, "b6_mg": 1.35, "b12_mcg": 0},

"aceite": {"magnesium_mg": 0, "zinc_mg": 0, "vitamin_d_iu": 0, "omega3_g": 0.8, "vitamin_c_mg": 0, "potassium_mg": 1, "selenium_mcg": 0, "b1_mg": 0, "b2_mg": 0, "b3_mg": 0, "b6_mg": 0, "b12_mcg": 0},
"aceite_oliva": {"magnesium_mg": 0, "zinc_mg": 0, "vitamin_d_iu": 0, "omega3_g": 0.8, "vitamin_c_mg": 0, "potassium_mg": 1, "selenium_mcg": 0, "b1_mg": 0, "b2_mg": 0, "b3_mg": 0, "b6_mg": 0, "b12_mcg": 0},
"mayonesa": {"magnesium_mg": 1, "zinc_mg": 0.1, "vitamin_d_iu": 7, "omega3_g": 5.0, "vitamin_c_mg": 0, "potassium_mg": 20, "selenium_mcg": 1.0, "b1_mg": 0.01, "b2_mg": 0.02, "b3_mg": 0.1, "b6_mg": 0.01, "b12_mcg": 0.1},
"ketchup": {"magnesium_mg": 13, "zinc_mg": 0.2, "vitamin_d_iu": 0, "omega3_g": 0.02, "vitamin_c_mg": 4.1, "potassium_mg": 315, "selenium_mcg": 0.7, "b1_mg": 0.01, "b2_mg": 0.05, "b3_mg": 1.4, "b6_mg": 0.16, "b12_mcg": 0},
"mostaza": {"magnesium_mg": 49, "zinc_mg": 0.6, "vitamin_d_iu": 0, "omega3_g": 0.2, "vitamin_c_mg": 0.3, "potassium_mg": 152, "selenium_mcg": 32.9, "b1_mg": 0.18, "b2_mg": 0.07, "b3_mg": 0.5, "b6_mg": 0.07, "b12_mcg": 0},

"azucar": {"magnesium_mg": 0, "zinc_mg": 0, "vitamin_d_iu": 0, "omega3_g": 0, "vitamin_c_mg": 0, "potassium_mg": 2, "selenium_mcg": 0.6, "b1_mg": 0, "b2_mg": 0, "b3_mg": 0, "b6_mg": 0, "b12_mcg": 0},
"miel": {"magnesium_mg": 2, "zinc_mg": 0.2, "vitamin_d_iu": 0, "omega3_g": 0, "vitamin_c_mg": 0.5, "potassium_mg": 52, "selenium_mcg": 0.8, "b1_mg": 0, "b2_mg": 0.04, "b3_mg": 0.12, "b6_mg": 0.02, "b12_mcg": 0},
"dulce_de_leche": {"magnesium_mg": 20, "zinc_mg": 0.8, "vitamin_d_iu": 15, "omega3_g": 0.02, "vitamin_c_mg": 1, "potassium_mg": 250, "selenium_mcg": 5, "b1_mg": 0.04, "b2_mg": 0.2, "b3_mg": 0.1, "b6_mg": 0.05, "b12_mcg": 0.4},
"mermelada": {"magnesium_mg": 3, "zinc_mg": 0.05, "vitamin_d_iu": 0, "omega3_g": 0.01, "vitamin_c_mg": 7, "potassium_mg": 77, "selenium_mcg": 0.2, "b1_mg": 0.01, "b2_mg": 0.02, "b3_mg": 0.1, "b6_mg": 0.02, "b12_mcg": 0},
"chocolate": {"magnesium_mg": 63, "zinc_mg": 2.0, "vitamin_d_iu": 0, "omega3_g": 0.05, "vitamin_c_mg": 0, "potassium_mg": 559, "selenium_mcg": 4.0, "b1_mg": 0.08, "b2_mg": 0.1, "b3_mg": 0.8, "b6_mg": 0.05, "b12_mcg": 0.2},
"helado": {"magnesium_mg": 14, "zinc_mg": 0.7, "vitamin_d_iu": 8, "omega3_g": 0.02, "vitamin_c_mg": 0.6, "potassium_mg": 199, "selenium_mcg": 1.8, "b1_mg": 0.04, "b2_mg": 0.24, "b3_mg": 0.1, "b6_mg": 0.05, "b12_mcg": 0.4},
"galletitas": {"magnesium_mg": 27, "zinc_mg": 0.7, "vitamin_d_iu": 0, "omega3_g": 0.05, "vitamin_c_mg": 0, "potassium_mg": 120, "selenium_mcg": 12, "b1_mg": 0.35, "b2_mg": 0.2, "b3_mg": 3.0, "b6_mg": 0.05, "b12_mcg": 0},
"cereal": {"magnesium_mg": 40, "zinc_mg": 3.0, "vitamin_d_iu": 150, "omega3_g": 0.02, "vitamin_c_mg": 20, "potassium_mg": 250, "selenium_mcg": 12, "b1_mg": 1.2, "b2_mg": 1.3, "b3_mg": 16, "b6_mg": 1.7, "b12_mcg": 2.4},
"granola": {"magnesium_mg": 95, "zinc_mg": 2.5, "vitamin_d_iu": 0, "omega3_g": 0.25, "vitamin_c_mg": 1, "potassium_mg": 450, "selenium_mcg": 12, "b1_mg": 0.3, "b2_mg": 0.2, "b3_mg": 2.0, "b6_mg": 0.2, "b12_mcg": 0},

"empanada_carne": {"magnesium_mg": 25, "zinc_mg": 2.0, "vitamin_d_iu": 2, "omega3_g": 0.03, "vitamin_c_mg": 1, "potassium_mg": 220, "selenium_mcg": 12, "b1_mg": 0.18, "b2_mg": 0.15, "b3_mg": 3.0, "b6_mg": 0.18, "b12_mcg": 0.8},
"empanada_pollo": {"magnesium_mg": 24, "zinc_mg": 1.0, "vitamin_d_iu": 2, "omega3_g": 0.03, "vitamin_c_mg": 1, "potassium_mg": 210, "selenium_mcg": 15, "b1_mg": 0.16, "b2_mg": 0.12, "b3_mg": 5.0, "b6_mg": 0.25, "b12_mcg": 0.2},
"porcion_pizza": {"magnesium_mg": 24, "zinc_mg": 1.5, "vitamin_d_iu": 10, "omega3_g": 0.03, "vitamin_c_mg": 1.5, "potassium_mg": 180, "selenium_mcg": 15, "b1_mg": 0.2, "b2_mg": 0.2, "b3_mg": 2.5, "b6_mg": 0.08, "b12_mcg": 0.4},
"milanesa": {"magnesium_mg": 25, "zinc_mg": 3.5, "vitamin_d_iu": 5, "omega3_g": 0.04, "vitamin_c_mg": 0, "potassium_mg": 280, "selenium_mcg": 20, "b1_mg": 0.14, "b2_mg": 0.18, "b3_mg": 5.0, "b6_mg": 0.35, "b12_mcg": 1.5},
"factura": {"magnesium_mg": 20, "zinc_mg": 0.6, "vitamin_d_iu": 5, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 100, "selenium_mcg": 12, "b1_mg": 0.25, "b2_mg": 0.18, "b3_mg": 2.0, "b6_mg": 0.04, "b12_mcg": 0.1},
"medialuna": {"magnesium_mg": 18, "zinc_mg": 0.7, "vitamin_d_iu": 5, "omega3_g": 0.03, "vitamin_c_mg": 0, "potassium_mg": 110, "selenium_mcg": 14, "b1_mg": 0.25, "b2_mg": 0.18, "b3_mg": 2.2, "b6_mg": 0.05, "b12_mcg": 0.1},
}
def get_food_micros(food_name: str):
    key = food_name.lower().strip()

    if key not in MICROS:
        print(f"⚠️ No encontré micros para: {key}")
        return empty_micros()

    return MICROS[key]


def calculate_micros(food_name: str, grams: float):
    micros = get_food_micros(food_name)
    multiplier = grams / 100

    result = {}

    for key, value in micros.items():
        result[key] = value * multiplier

    print(f"🧬 Micros calculados para {food_name} ({grams}g):", result)

    return result