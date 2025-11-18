# Datos de la losa
    largo_l = float(input("Largo de la losa (m): "))
    ancho_l = float(input("Ancho de la losa (m): "))
    esp_l = float(input("Espesor de la losa (m): "))

    # Datos del muro
    largo_m = float(input("\nLargo del muro (m): "))
    alto_m = float(input("Alto del muro (m): "))
    esp_m = float(input("Espesor del muro (m): "))

    # Volúmenes
    vol_losa = largo_l * ancho_l * esp_l
    vol_muro = largo_m * alto_m * esp_m
    vol_total = vol_losa + vol_muro

    # Materiales aproximados por m³ de concreto
    cemento = vol_total * 7     # bolsas
    arena = vol_total * 0.5     # m³
    grava = vol_total * 0.8     # m³
    agua = vol_total * 150      # litros

    print("\n-----------------------------")
    print("        RESULTADOS")
    print("-----------------------------")

    print(f"Volumen de la losa: {vol_losa:.2f} m³")
    print(f"Volumen del muro: {vol_muro:.2f} m³")
    print(f"Volumen total: {vol_total:.2f} m³\n")

    print("Materiales necesarios:")
    print(f"Cemento: {cemento:.1f} bolsas")
    print(f"Arena: {arena:.2f} m³")
    print(f"Grava: {grava:.2f} m³")
    print(f"Agua: {agua:.1f} litros")


# Ejecutar programa
calcular_materiales()