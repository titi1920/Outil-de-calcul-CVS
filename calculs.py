c_eau = 4.186
f_eau = 0.86
f_air = 0.32
pi = 3.1416

def calcul_hyd_debit(puissance_w, t_depart, t_retour):
    """Retourne le débit en l/h."""
    delta_t = t_depart - t_retour
    return puissance_w * f_eau / delta_t
    
def calcul_hyd_puissance(debit_l_h, t_depart, t_retour):
    """Retourne la puissance en W."""
    delta_t = t_depart - t_retour
    return debit_l_h / f_eau * delta_t
    
def calcul_hyd_delta_t(debit_l_h, puissance_w):
    """Retourne le delta t en °K"""
    return puissance_w * f_eau / debit_l_h

def calcul_hyd_debit_m3_h(puissance_kw, t_depart, t_retour):
    """Retourne le débit en m³/h."""
    return puissance_kw * f_eau / (t_depart - t_retour)

def calcul_deltapv100(debit_m3_h, kvs):
    """retourne le deltaPv100 en kPa"""
    return ((debit_m3_h / kvs) * (debit_m3_h / kvs)) * 100
    
def calcul_hyd_autorite(deltapv100, deltap_debit_variable_mce):
    """Retourne l'autorité de la vanne"""
    return deltapv100 / (deltapv100 + (deltap_debit_variable_mce * 10))

COEFFICIENTS_DILATATION = {
    "Acier - 0.0114 mm/m/k" : 0.0114,
    "Acier inox - 0.0172 mm/m/k" : 0.0172,
    "Fonte - 0.0100 mm/m/k" : 0.0100,
    "Cuivre - 0.0162 mm/m/k" : 0.0162,
    "PVC - 0.0800 mm/m/k" : 0.0800,
    "PE - 0.2000 mm/m/k" : 0.2000,
}

def calcul_hyd_dilatation(materiau, longueur_m, t_max, t_min):
    """Retourne la dilatation en mm."""
    coefficient = COEFFICIENTS_DILATATION[materiau]
    return coefficient * longueur_m * (t_max - t_min)



def calcul_ven_gaines_circulaire_vitesse(debit_m3_h, diametre) :
    """Retourne la vitesse en m/s"""
    surface = pi * (diametre / 2000)**2
    return debit_m3_h / surface / 3600
    
def calcul_ven_gaines_rectangulaire_vitesse(debit_m3_h, largeur, hauteur):
    """Retourne la vitesse en m/s"""
    return debit_m3_h / ((largeur / 1000) * (hauteur / 1000)) / 3600
    
def calcul_ven_grilles_circulaire_vitesse(debit_m3_h, diametre, surface_libre) :
    """Retourne la vitesse en m/s"""
    surface = pi * (diametre / 2000)**2
    return debit_m3_h / (surface * (surface_libre / 100)) / 3600
    
def calcul_ven_grilles_rectangulaire_vitesse(debit_m3_h, largeur, hauteur, surface_libre):
    """Retourne la vitesse en m/s"""
    return debit_m3_h / (((largeur / 1000) * (hauteur / 1000))* (surface_libre / 100)) / 3600
    
def calcul_ven_puissance_batterie_chaud_monobloc(t1_air_neuf, t2_air_pulse, t3_air_extrait, rendement, debit):
    """Retourne la puissance de la batterie de chaud"""
    return debit * f_air * (t2_air_pulse - (t1_air_neuf + ((rendement / 100) * (t3_air_extrait - t1_air_neuf))))

def calcul_ven_debit_hydraulique_batterie_chaud_monobloc(q_batterie, t_depart, t_retour):
    """Retourne le débit hydraulique de la batterie de chaud"""
    return q_batterie * f_eau / (t_depart - t_retour)

M3_H_PAR_M2 = {
    "1.01 Habitat collectif (0.83 m³/h/m²)" : 0.83,
    "1.02 Habitat individuel (0.58 m³/h/m²)" : 0.58,
    "2.01 Chambre d'hôtel (1.9 m³/h/m²)" : 1.9,
    "2.02 Réception, zone d'accueil (5.8 m³/h/m²)" : 5.8,
    "3.01 Bureau individuel (2.6 m³/h/m²)" : 2.6,
    "3.02 Bureau paysagé (2.9 m³/h/m²)" : 2.9,
    "3.03 Salle de réunion (9.7 m³/h/m²)" : 9.7,
    "3.04 Hall des guichets, zone clientèle (2.4 m³/h/m²)" : 2.4,
    "4.01 Salle d'école (7.3 m³/h/m²)" : 7.3,
    "4.02 Salle des maîtres (7.3 m³/h/m²)" : 7.3,
    "4.03 Bibliothèque (5.8 m³/h/m²)" : 5.8,
    "4.04 Auditoire (9.7 m³/h/m²)" : 9.7,
    "4.05 Local d'enseignement spécialisé (5.8 m³/h/m²)" : 5.8,
    "5.01 Magasin d'alimentation (3.6 m³/h/m²)" : 3.6,
    "5.02 Magasin grande surface (3.6 m³/h/m²)" : 3.6,
    "5.03 Magasin de meubles, bricolage et horticulture (1.9 m³/h/m²)" : 1.9,
    "6.01 Restaurant (14.5 m³/h/m²)" : 14.5,
    "6.02 Restaurant self-service (14.5 m³/h/m²)" : 14.5,
    "6.03 Cuisine de restaurant (9.7 m³/h/m²)" : 9.7,
    "6.04 Cuisine de restaurant self-service (9.7 m³/h/m²)" : 9.7,
    "7.01 Salle de spectacle (9.7 m³/h/m²)" : 9.7,
    "7.02 Salle polyvalente (9.7 m³/h/m²)" : 9.7,
    "7.03 Halle d'exposition (9.7 m³/h/m²)" : 9.7,
    "8.01 Chambre d'hôpitale (1.9 m³/h/m²)" : 1.9,
    "8.02 Bureau de service hospitalier (9.7 m³/h/m²)" : 9.7,
    "8.03 Locaux médicaux (5.8 m³/h/m²)" : 5.8,
    "9.01 Production (travail lourd) (3.2 m³/h/m²)" : 3.2,
    "9.02 Production (travail fin) (1.9 m³/h/m²)" : 1.9,
    "9.03 Laboratoire (1.9 m³/h/m²)" : 1.9,
    "10.01 Entrepôt (1.2 m³/h/m²)" : 1.2,
    "11.01 Salle de gymnastique (3.6 m³/h/m²)" : 3.6,
    "11.02 Salle de fitness (7.3 m³/h/m²)" : 7.3,
    "11.03 Piscine couverte (4.8 m³/h/m²)" : 4.8,
    "12.01 Surface de dégagement (0.5 m³/h/m²)" : 0.5,
    "12.02 Surface de dégagement 24h (0.5 m³/h/m²)" : 0.5,
    "12.03 Cage d'escalier (0.5 m³/h/m²)" : 0.5,
    "12.04 Local secondaire (0.5 m³/h/m²)" : 0.5,
    "12.05 Cuisine, kitchenette (14.5 m³/h/m²)" : 14.5,
    "12.06 WC, salle de bain, douche (8.0 m³/h/m²)" : 8.0,
    "12.07 WC (8.0 m³/h/m²)" : 8.0,
    "12.08 Vestiaure, douche (20.0 m³/h/m²)" : 20.0,
    "12.09 Garage collectif (0.0 m³/h/m²)" : 0.0,
    "12.10 Buanderie, séchoir (4.0 m³/h/m²)" : 4.0,
    "12.11 Chambre froide (0.0 m³/h/m²)" : 0.0,
    "12.12 Salle de serveur (0.5 m³/h/m²)" : 0.5,
}

def calcul_ven_debit_par_local_avec_surface(debit_m2, surface_local):
    """Retourne le débit de ventilation du local"""
    debit = M3_H_PAR_M2[debit_m2]
    return debit * surface_local
    
M3_H_PAR_PERSONNE = {
    "1.01 Habitat collectif (29 m³/h/pers.)" : 29,
    "1.02 Habitat individuel (29 m³/h/pers.)" : 29,
    "2.01 Chambre d'hôtel (29 m³/h/pers.)" : 29,
    "2.02 Réception, zone d'accueil (29 m³/h/pers.)" : 29,
    "3.01 Bureau individuel (36 m³/h/pers.)" : 36,
    "3.02 Bureau paysagé (29 m³/h/pers.)" : 29,
    "3.03 Salle de réunion (29 m³/h/pers.)" : 29,
    "3.04 Hall des guichets, zone clientèle (29 m³/h/pers.)" : 29,
    "4.01 Salle d'école (29 m³/h/pers.)" : 29,
    "4.02 Salle des maîtres (29 m³/h/pers.)" : 29,
    "4.03 Bibliothèque (29 m³/h/pers.)" : 29,
    "4.04 Auditoire (29 m³/h/pers.)" : 29,
    "4.05 Local d'enseignement spécialisé (29 m³/h/pers.)" : 29,
    "5.01 Magasin d'alimentation (29 m³/h/pers.)" : 29,
    "5.02 Magasin grande surface (29 m³/h/pers.)" : 29,
    "5.03 Magasin de meubles, bricolage et horticulture (29 m³/h/pers.)" : 29,
    "6.01 Restaurant (29 m³/h/pers.)" : 29,
    "6.02 Restaurant self-service (29 m³/h/pers.)" : 29,
    "6.03 Cuisine de restaurant (48 m³/h/pers.)" : 48,
    "6.04 Cuisine de restaurant self-service (48 m³/h/pers.)" : 48,
    "7.01 Salle de spectacle (29 m³/h/pers.)" : 29,
    "7.02 Salle polyvalente (29 m³/h/pers.)" : 29,
    "7.03 Halle d'exposition (29 m³/h/pers.)" : 29,
    "8.01 Chambre d'hôpital (29 m³/h/pers.)e" : 29,
    "8.02 Bureau de service hospitalier (29 m³/h/pers.)" : 29,
    "8.03 Locaux médicaux (29 m³/h/pers.)" : 29,
    "9.01 Production - travail lourd (48 m³/h/pers.)" : 48,
    "9.02 Production - travail fin (29 m³/h/pers.)" : 29,
    "9.03 Laboratoire (29 m³/h/pers.)" : 29,
    "10.01 Entrepôt (48 m³/h/pers.)" : 48,
    "11.01 Salle de gymnastique (73 m³/h/pers.)" : 73,
    "11.02 Salle de fitness (73 m³/h/pers.)" : 73,
    "11.03 Piscine couverte (48 m³/h/pers.)" : 48,
    "12.01 Surface de dégagement (29 m³/h/pers.)" : 29,
    "12.02 Surface de dégagement 24h (29 m³/h/pers.)" : 29,
    "12.03 Cage d'escalier (29 m³/h/pers.)" : 29,
    "12.04 Local secondaire (29 m³/h/pers.)" : 29,
    "12.05 Cuisine, kitchenette (29 m³/h/pers.)" : 29,
    "12.06 WC, salle de bain, douche (29 m³/h/pers.)" : 29,
    "12.07 WC (29 m³/h/pers.)" : 29,
    "12.08 Vestiaure, douche (29 m³/h/pers.)" : 29,
    "12.09 Garage collectif (29 m³/h/pers.)" : 29,
    "12.10 Buanderie, séchoir (29 m³/h/pers.)" : 29,
    "12.11 Chambre froide (29 m³/h/pers.)" : 29,
    "12.12 Salle de serveur (29 m³/h/pers.)" : 29,
}

def calcul_ven_debit_par_local_avec_personne(debit_personne, nombre_personne):
    """Retourne le débit de ventilation du local"""
    debit = M3_H_PAR_PERSONNE[debit_personne]
    return debit * nombre_personne

def calcul_ven_debit_par_m2(debit, surface_local):
    """Retourne le débit par m²"""
    return debit / surface_local


def calcul_san_puissance_groupe_ecs (t_ef, t_ec, contenance, temps_chauffe):
    """Retourne la puissance du groupe chauffage ecs"""
    return (contenance * c_eau * (t_ec - t_ef))/(temps_chauffe * 60)
    
def calcul_san_debit_groupe_ecs_cote_chauffage (q_ecs, ch_depart, ch_retour):
    """Retourne le débit du groupe chauffage ecs"""
    return q_ecs * f_eau / (ch_depart - ch_retour)
    
def calcul_san_debit_groupe_ecs_cote_sanitaire (q_ecs, t_ec, t_ef):
    """Retourne le débit du groupe chauffage ecs"""
    return q_ecs * f_eau / (t_ec - t_ef)
