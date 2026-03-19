Pandas

problematicke sloupce jsou tyto, jelikoz maji spatne datove typy:
 lamp_distance_cm     330 non-null    str
 temperature_c        326 non-null    str
 voltage_v            326 non-null    str
 current_a            326 non-null    str
 timestamp            326 non-null    str

 spatne datove typy u typu, ktere maji bit cislo jsem pouzil for cyklus, a zmenil jsem jejich typ na cislo
 na timestamp jsem pouzil pd.to_datetime

 na upraveni zapornych hodnot jsem pomoci df.loc zmenil to, ze kdyz je hodnota mene nez 0, tak se to rovna None
 stejne jsem udelal pro angle_deg, ale > 90 = None

