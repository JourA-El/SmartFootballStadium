
% ==========================================
% SMART FOOTBALL STADIUM - KNOWLEDGE BASE
% ==========================================

% ------------------------------------------
% 1. CAPACITE DES PORTES
% ------------------------------------------

gate_capacity(gate_a, 5000).
gate_capacity(gate_b, 5000).
gate_capacity(gate_c, 5000).
gate_capacity(gate_d, 5000).
gate_capacity(gate_e, 5000).
gate_capacity(gate_f, 5000).

% ------------------------------------------
% 2. CAPACITE DES SECTEURS
% ------------------------------------------

sector_capacity(sector_a, 5000).
sector_capacity(sector_b, 5000).
sector_capacity(sector_c, 5000).
sector_capacity(sector_d, 5000).
sector_capacity(sector_e, 5000).
sector_capacity(sector_f, 5000).

% ------------------------------------------
% 3. ACCESSIBILITE DES SECTEURS
% ------------------------------------------

accessible(sector_a).
accessible(sector_b).
accessible(sector_c).
accessible(sector_d).

% ------------------------------------------
% 4. CAPACITE DES CRENEAUX
% ------------------------------------------

slot_capacity(slot_1, 5000).
slot_capacity(slot_2, 5000).
slot_capacity(slot_3, 5000).
slot_capacity(slot_4, 5000).
slot_capacity(slot_5, 5000).
slot_capacity(slot_6, 5000).

% ==========================================
% 5. REGLES DE VALIDATION
% ==========================================

% Vérification de la capacité d'une porte

gate_available(Gate, Assigned) :-
    integer(Assigned),
    Assigned >= 0,
    gate_capacity(Gate, Capacity),
    Assigned < Capacity.

% Vérification de la capacité d'un secteur

sector_available(Sector, Assigned) :-
    integer(Assigned),
    Assigned >= 0,
    sector_capacity(Sector, Capacity),
    Assigned < Capacity.

% Vérification de la capacité d'un créneau

slot_available(Slot, Assigned) :-
    integer(Assigned),
    Assigned >= 0,
    slot_capacity(Slot, Capacity),
    Assigned < Capacity.

% Vérification de l'accessibilité

valid_accessibility(Sector, reduced_mobility) :-
    accessible(Sector).

valid_accessibility(_, normal).

% ==========================================
% 6. VALIDATION COMPLETE
% ==========================================

valid_assignment(
    Gate,
    Sector,
    Slot,
    GateAssigned,
    SectorAssigned,
    SlotAssigned,
    Priority
) :-

    gate_available(Gate, GateAssigned),

    sector_available(Sector, SectorAssigned),

    slot_available(Slot, SlotAssigned),

    valid_accessibility(Sector, Priority).

% ==========================================
% 7. TESTS
% ==========================================

test_gate :-
    gate_available(gate_a, 4000).

test_accessibility :-
    valid_accessibility(sector_a, reduced_mobility).

test_assignment :-
    valid_assignment(
        gate_a,
        sector_a,
        slot_1,
        4000,
        3000,
        2000,
        reduced_mobility
    ).

test_inaccessible_sector :-
    \+ valid_accessibility(sector_e, reduced_mobility).

test_full_gate :-
    \+ gate_available(gate_a, 5000).
