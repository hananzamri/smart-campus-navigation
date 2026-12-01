
# Sejong University campus walking distances
#
# Unit: metres (m)
# Values are user-provided walking distance estimates.
#
# Format:
# ("Location A", "Location B"): distance_in_metres
#
# All connections are bidirectional.

CAMPUS_DISTANCES = {

    # Western campus
    ("Kimwon-gwan", "Mozart Hall"): 10,
    ("Mozart Hall", "Daeyang Hall"): 50,
    ("Mozart Hall", "Jiphyeon-gwan"): 80,
    ("Jiphyeon-gwan", "Gunja-gwan"): 60,
    ("Gunja-gwan", "Gwanggaeto-gwan"): 80,

    # Central campus
    ("Gwanggaeto-gwan", "Yidang-gwan"): 130,
    ("Yidang-gwan", "Jingwan Hall"): 60,
    ("Jingwan Hall", "Yongdeok-gwan"): 40,
    ("Jingwan Hall", "Daeyang Tower"): 50,
    ("Daeyang Tower", "Aejiheon Chapel"): 40,
    ("Aejiheon Chapel", "Yongdeok-gwan"): 50,
    ("Aejiheon Chapel", "Jingwan Hall"): 50,

    # Northern campus
    ("Yongdeok-gwan", "Hong Jin Structure Research Center"): 50,
    ("Hong Jin Structure Research Center", "Sejong Elementary School"): 120,
    ("Sejong Elementary School", "Center for Future Education Annex"): 30,
    ("Center for Future Education Annex", "Sejong Elementary School Auditorium"): 60,
    ("Sejong Elementary School Auditorium", "Yeongsil-gwan"): 100,
    ("Yeongsil-gwan", "Chungmu-gwan"): 50,

    # Eastern campus
    ("Chungmu-gwan", "Yulgok-gwan"): 50,
    ("Yulgok-gwan", "Dasan-gwan"): 70,
    ("Dasan-gwan", "Parking Garage"): 10,
    ("Parking Garage", "Dongcheon-gwan (University Library)"): 120,
    ("Dongcheon-gwan (University Library)", "Ujeong-dang"): 50,
    ("Ujeong-dang", "Sejong University Museum"): 60,
    ("Sejong University Museum", "Asadal Pond"): 40,

    # Southern campus
    ("Asadal Pond", "Daeyang AI Center"): 60,
    ("Daeyang AI Center", "Athletics Field"): 80,
    ("Athletics Field", "Sejong-gwan"): 40,
    ("Sejong-gwan", "Student Center"): 70,
    ("Student Center", "Daeyang Hall"): 100,
    ("Sejong-gwan", "Aejiheon Chapel"): 100,

    # Western-central connections
    ("Jiphyeon-gwan", "Daeyang Hall"): 70,
    ("Gunja-gwan", "Daeyang Hall"): 120,
    ("Gwanggaeto-gwan", "Aejiheon Chapel"): 100,

    # Eastern-central connections
    ("Jingwan Hall", "Yulgok-gwan"): 120,
    ("Yulgok-gwan", "Dongcheon-gwan (University Library)"): 40,
    ("Dasan-gwan", "Chungmu-gwan"): 60,

    # Main Gate
    ("Main Gate", "Student Center"): 40,
    ("Main Gate", "Sejong-gwan"): 120,
    ("Main Gate", "Daeyang Hall"): 70,

    # Back Gate
    ("Back Gate", "Sejong Elementary School"): 50,
    ("Back Gate", "Saenal-gwan (Center for Future Education)"): 50,
    ("Saenal-gwan (Center for Future Education)",
     "Mubang-gwan (Sejong Cyber University)"): 40,
}
