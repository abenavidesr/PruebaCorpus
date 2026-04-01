def leer_archivos(ruta_archivo):
    pacientes = {}
    archivo = open(ruta_archivo)
    titulos = archivo.readline().split(",")
    print(titulos)
    
    linea = archivo.readline()
    while len(linea) >0:
        datos = linea.split(",")
        id_paciente = datos[0]
        paciente = {}
        age = int(datos[1])
        gender = datos[2]
        systolic_bp = int(datos[3])
        diastolic_bp = int(datos[4])
        cholesterol_total = int(datos[5])
        hdl = int(datos[6])
        ldl = int(datos[7])
        glucose_fasting = int(datos[8])
        hba1c = float(datos[9])
        smoker = datos[10] == "yes"
        family_history_cvd = datos[11] =="yes"
        
        paciente["age"] = age
        paciente["gender"] = gender
        paciente["systolic_bp"] = systolic_bp
        paciente["diastolic_bp"] = diastolic_bp
        paciente["cholesterol_total"] = cholesterol_total
        paciente["hdl"] = hdl
        paciente["ldl"] = ldl
        paciente["glucose_fasting"] = glucose_fasting
        paciente["hba1c"] = hba1c
        paciente["smoker"] = smoker
        paciente["family_history_cvd"] = family_history_cvd
        paciente["risk_score"] = risk_score(paciente)
        pacientes[id_paciente] = paciente
        linea = archivo.readline()
    archivo.close()
    return pacientes

def risk_score(paciente):
    if paciente["hba1c"]>=6.5 or paciente["glucose_fasting"] >=126:
        diabetes = True    
    else:
        diabetes = False
    if paciente["gender"] == "M":
        score = risk_score_men(paciente["age"], paciente["cholesterol_total"], paciente["hdl"], paciente["systolic_bp"], paciente["diastolic_bp"], paciente["smoker"], diabetes)
    else:
        score = risk_score_female(paciente["age"], paciente["cholesterol_total"], paciente["hdl"], paciente["systolic_bp"], paciente["diastolic_bp"], paciente["smoker"], diabetes)
    
    return score

def risk_score_men(age: int, cholesterol_total: int, hdl: int, systolic_bp: int, diastolic_bp: int,smoker: bool, diabetes: bool):
    puntaje = 0
    if age >=30 and age <=34:
        puntaje -=1
    elif age >=35 and age <=39:
        puntaje +=0
    elif age >=40 and age <=44:
        puntaje +=1
    elif age >=45 and age <=49:
        puntaje +=2
    elif age >=50 and age <=54:
        puntaje +=3
    elif age >=55 and age <=59:
        puntaje +=4
    elif age >=60 and age <=64:
        puntaje +=5
    elif age >=65 and age <=69:
        puntaje +=6
    elif age >=70 and age <=74:
        puntaje +=7
    
    if cholesterol_total <160:
        puntaje -= 3
    elif cholesterol_total >=160 and cholesterol_total <=199:
        puntaje += 0
    elif cholesterol_total >= 200 and cholesterol_total <=239:
        puntaje += 1
    elif cholesterol_total >=240 and cholesterol_total <=279:
        puntaje += 2
    elif cholesterol_total >=280:
        puntaje += 3
        
    if hdl <35:
        puntaje += 2
    elif hdl >= 35 and hdl <=44:
        puntaje += 1
    elif hdl >=45 and hdl <=49:
        puntaje += 0
    elif hdl >=50 and hdl <=59:
        puntaje += 0
    elif hdl >=60:
        puntaje -=2
    
    
    if systolic_bp <= 129 and diastolic_bp <= 84:
        puntaje += 0
    elif systolic_bp >=130 and systolic_bp <=139 or diastolic_bp >=85 and diastolic_bp <=89:
        puntaje += 1
    elif systolic_bp >=140 and systolic_bp <=159 or diastolic_bp >=90 and diastolic_bp <=99:
        puntaje += 2
    elif systolic_bp >=160 or diastolic_bp >=100:
        puntaje += 3  
    
    if diabetes == True:
        puntaje += 2
    
    if smoker == True:
        puntaje += 2
    
    return puntaje


        
def risk_score_female(age: int, cholesterol_total: int, hdl: int, systolic_bp: int, diastolic_bp: int,smoker: bool, diabetes: bool):
    puntaje = 0
    if age >=30 and age <=34:
        puntaje -=9
    elif age >=35 and age <=39:
        puntaje -=4
    elif age >=40 and age <=44:
        puntaje += 0
    elif age >=45 and age <=49:
        puntaje += 3
    elif age >=50 and age <=54:
        puntaje += 6
    elif age >=55 and age <=59:
        puntaje += 8
    elif age >=60 and age <=64:
        puntaje += 8 
    elif age >=65 and age <=69:
        puntaje += 8
    elif age >=70 and age <=74:
        puntaje += 8
    
    
    if cholesterol_total <160:
        puntaje -= 2
    elif cholesterol_total >=160 and cholesterol_total <=199:
        puntaje += 0
    elif cholesterol_total >= 200 and cholesterol_total <=239:
        puntaje += 1
    elif cholesterol_total >=240 and cholesterol_total <=279:
        puntaje += 1
    elif cholesterol_total >=280:
        puntaje += 3
        
    if hdl <35:
        puntaje += 5
    elif hdl >= 35 and hdl <=44:
        puntaje += 2
    elif hdl >=45 and hdl <=49:
        puntaje += 1
    elif hdl >=50 and hdl <=59:
        puntaje += 0
    elif hdl >=60:
        puntaje -=3
    
    if systolic_bp < 120 and diastolic_bp < 80:
        puntaje -= 3
    elif systolic_bp >= 120 and systolic_bp <= 129 and diastolic_bp>= 80 and diastolic_bp <= 84:
        puntaje += 0
    elif systolic_bp >=130 and systolic_bp <=139 or diastolic_bp >=85 and diastolic_bp <=89:
        puntaje += 0
    elif systolic_bp >=140 and systolic_bp <=159 or diastolic_bp >=90 and diastolic_bp <=99:
        puntaje += 2
    elif systolic_bp >=160 or diastolic_bp >=100:
        puntaje += 3  
    
    if diabetes == True:
        puntaje += 4
    
    if smoker == True:
        puntaje += 2
    
    return puntaje

    