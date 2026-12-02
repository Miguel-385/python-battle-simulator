
# =============================================
#   BATALLA POR TURNOS: GUERRERO VS ORCO
# =============================================

# ---- CLASES ----

class Personaje: 
    """Clase base para todos los personajes."""
    def __init__(self, nombre, vida, escudo):
        self.nombre = nombre
        self.vida = vida
        self.escudo = escudo

    def esta_vivo(self):
        return self.vida > 0

    def recibir_daño(self, daño):
        daño_real = max(0, daño - self.escudo)
        self.vida -= daño_real
        return daño_real
            
    def __str__(self):
        return f"{self.nombre} | Vida: {self.vida} | Escudo: {self.escudo}"


class Guerrero(Personaje):
    """El guerrero tiene un escudo alto que bloquea bastante daño."""
    def __init__(self):
        super().__init__(nombre="Guerrero", vida=120, escudo=10)

    def recibir_daño(self, daño):
        # El guerrero bloquea el 50% del daño restante tras el escudo
        daño_reducido = max(0, daño - self.escudo)
        daño_real = int(daño_reducido * 0.5)
        self.vida -= daño_real
        return daño_real


class Orco(Personaje):
    """El orco tiene mucha vida pero poco escudo. Su furia aumenta su daño."""
    def __init__(self):
        super().__init__(nombre="Orco", vida=150, escudo=3)
        self.furia = 0  # atributo especial del Orco

    def recibir_daño(self, daño):
        # El orco absorbe el daño con su escudo básico sin reducción extra
        daño_real = max(0, daño - self.escudo)
        self.vida -= daño_real
        return daño_real

    def atacar(self, daño_base):
        """El orco ataca y su furia sube 1 por turno."""
        self.furia += 1
        return daño_base + self.furia  # furia incrementa el daño


# ---- FUNCIÓN DE BATALLA ----

def simular_batalla():
    guerrero = Guerrero()
    orco = Orco()

    # Lista de daños por turno para cada personaje
    daños_guerrero = [5, 10, 20, 25, 35, 45, 50, 65, 70, 80]
    daños_orco     = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    # Diccionario para guardar el historial de la batalla
    historial = {
        "turnos": [],
        "ganador": None
    }

    print("=" * 50)
    print("   COMIENZA LA BATALLA")
    print("=" * 50)
    print(f"  {guerrero}")
    print(f"  {orco}")
    print("=" * 50)

    num_turnos = len(daños_guerrero)

    for turno in range(num_turnos):
        print(f"\n--- TURNO {turno + 1} ---")

        # El Guerrero ataca al Orco
        daño_g = daños_guerrero[turno]
        daño_recibido_orco = orco.recibir_daño(daño_g)
        print(f"  {guerrero.nombre} ataca con {daño_g} → {orco.nombre} recibe {daño_recibido_orco} de daño real")

        # El Orco ataca al Guerrero (con furia acumulada)
        daño_base_o = daños_orco[turno]
        daño_o = orco.atacar(daño_base_o)
        daño_recibido_guerrero = guerrero.recibir_daño(daño_o)
        print(f"  {orco.nombre} ataca con {daño_o} (furia={orco.furia}) → {guerrero.nombre} recibe {daño_recibido_guerrero} de daño real")

        print(f"  Estado → {guerrero.nombre}: {guerrero.vida} HP | {orco.nombre}: {orco.vida} HP")

        # Guardar turno en el historial (uso de diccionario y listas)
        historial["turnos"].append({
            "turno": turno + 1,
            "vida_guerrero": guerrero.vida,
            "vida_orco": orco.vida
        })

        # Comprobar si alguien murió
        if not orco.esta_vivo() and not guerrero.esta_vivo():
            historial["ganador"] = "Empate"
            break
        elif not orco.esta_vivo():
            historial["ganador"] = guerrero.nombre
            break
        elif not guerrero.esta_vivo():
            historial["ganador"] = orco.nombre
            break
    else:
        # Se acabaron los turnos: gana quien tenga más vida
        if guerrero.vida > orco.vida:
            historial["ganador"] = guerrero.nombre
        elif orco.vida > guerrero.vida:
            historial["ganador"] = orco.nombre
        else:
            historial["ganador"] = "Empate"

    # ---- RESULTADO FINAL ----
    print("\n" + "=" * 50)
    print("   FIN DE LA BATALLA")
    print("=" * 50)
    print(f"  Ganador: {historial['ganador']}")
    print(f"  Total de turnos jugados: {len(historial['turnos'])}")

    # Uso de métodos de strings: resumen en mayúsculas
    resumen = f"batalla terminada en {len(historial['turnos'])} turnos. ganador: {historial['ganador']}"
    print(f"\n  Resumen: {resumen.upper()}")

    # Uso de métodos de listas: vida mínima registrada por cada personaje
    vidas_guerrero = [x["vida_guerrero"] for x in historial["turnos"]]
    vidas_orco     = [x["vida_orco"]     for x in historial["turnos"]]
    print(f"\n  Vida mínima del {guerrero.nombre}: {min(vidas_guerrero)} HP")
    print(f"  Vida mínima del {orco.nombre}: {min(vidas_orco)} HP")

    # Uso del diccionario: mostrar historial turno a turno
    print("\n  Historial de vida por turno:")
    for entrada in historial["turnos"]:
        print(f"    Turno {entrada['turno']}: Guerrero={entrada['vida_guerrero']} HP | Orco={entrada['vida_orco']} HP")

    print("=" * 50)


# ---- EJECUTAR ----
simular_batalla()
