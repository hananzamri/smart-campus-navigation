
# Provisional pedestrian connections based on the
# official Sejong University campus map.
#
# These connections must be checked against actual
# pedestrian access before final use.
#
# All connections are intended to be bidirectional.

CAMPUS_EDGES = [

    # Western campus
    ("Kimwon-gwan", "Mozart Hall"),
    ("Mozart Hall", "Daeyang Hall"),
    ("Mozart Hall", "Jiphyeon-gwan"),
    ("Jiphyeon-gwan", "Gunja-gwan"),
    ("Gunja-gwan", "Gwanggaeto-gwan"),

    # Central campus
    ("Gwanggaeto-gwan", "Yidang-gwan"),
    ("Yidang-gwan", "Jingwan Hall"),
    ("Jingwan Hall", "Yongdeok-gwan"),
    ("Jingwan Hall", "Daeyang Tower"),
    ("Daeyang Tower", "Aejiheon Chapel"),
    ("Aejiheon Chapel", "Yongdeok-gwan"),
    ("Aejiheon Chapel", "Jingwan Hall"),

    # Northern campus
    ("Yongdeok-gwan", "Hong Jin Structure Research Center"),
    ("Hong Jin Structure Research Center", "Sejong Elementary School"),
    ("Sejong Elementary School", "Center for Future Education Annex"),
    ("Center for Future Education Annex", "Sejong Elementary School Auditorium"),
    ("Sejong Elementary School Auditorium", "Yeongsil-gwan"),
    ("Yeongsil-gwan", "Chungmu-gwan"),

    # Eastern campus
    ("Chungmu-gwan", "Yulgok-gwan"),
    ("Yulgok-gwan", "Dasan-gwan"),
    ("Dasan-gwan", "Parking Garage"),
    ("Parking Garage", "Dongcheon-gwan (University Library)"),
    ("Dongcheon-gwan (University Library)", "Ujeong-dang"),
    ("Ujeong-dang", "Sejong University Museum"),
    ("Sejong University Museum", "Asadal Pond"),

    # Southern campus
    ("Asadal Pond", "Daeyang AI Center"),
    ("Daeyang AI Center", "Athletics Field"),
    ("Athletics Field", "Sejong-gwan"),
    ("Sejong-gwan", "Student Center"),
    ("Student Center", "Daeyang Hall"),
    ("Sejong-gwan", "Aejiheon Chapel"),

    # Connections around the western-central area
    ("Jiphyeon-gwan", "Daeyang Hall"),
    ("Gunja-gwan", "Daeyang Hall"),
    ("Gwanggaeto-gwan", "Aejiheon Chapel"),

    # Connections around the eastern-central area
    ("Jingwan Hall", "Yulgok-gwan"),
    ("Yulgok-gwan", "Dongcheon-gwan (University Library)"),
    ("Dasan-gwan", "Chungmu-gwan"),

    # Main Gate
    ("Main Gate", "Student Center"),
    ("Main Gate", "Sejong-gwan"),
    ("Main Gate", "Daeyang Hall"),

    # Back Gate
    ("Back Gate", "Sejong Elementary School"),
    ("Back Gate", "Saenal-gwan (Center for Future Education)"),
    ("Saenal-gwan (Center for Future Education)",
     "Mubang-gwan (Sejong Cyber University)"),
]
