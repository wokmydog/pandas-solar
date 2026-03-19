Pandas

problematicke sloupce jsou tyto, jelikoz maji spatne datove typy:
 lamp_distance_cm     330 non-null    str
 temperature_c        326 non-null    str
 voltage_v            326 non-null    str
 current_a            326 non-null    str
 timestamp            326 non-null    str

 spatne datove typy u typu, ktere maji bit cislo jsem pouzil for cyklus, a zmenil jsem jejich typ na cislo
 na timestamp jsem pouzil pd.to_datetime

 na upraveni zapornych hodnot jsem pomoci df.loc zmenil to, ze kdyz je hodnota < 0 = None
 stejne jsem udelal pro angle_deg, ale > 90 = None

 na doplnovani hodnot jsem udelal for cyklus, ktery prochazi vzechny sloupce. ciselne sloupce kde jsou chybejici hodnoty to vyplni medianem a do textovych sloupcu to da (mode()[0]), coz je nejcastejsi hodnota ve sloupci

