def calculate_utility(waiting_time, distance, risk,
                      alpha=2, beta=0.01, gamma=3):

    """
    Calcule l'utilité d'une option d'entrée au stade.

    waiting_time : temps d'attente en minutes
    distance : distance à parcourir en mètres
    risk : niveau de risque entre 0 et 10
    """

    utility = (
        100
        - alpha * waiting_time
        - beta * distance
        - gamma * risk
    )

    return utility