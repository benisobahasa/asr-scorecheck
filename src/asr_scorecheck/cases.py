"""Small Indonesian and English cases, each aimed at one kind of mistake."""

CASES = {
    "identical": (["saya pergi ke pasar"], ["saya pergi ke pasar"]),
    "unequal_lengths": (
        ["ya", "kami akan berangkat ke kota besok pagi sekali"],
        ["tidak", "kami akan berangkat ke kota besok pagi sekali"],
    ),
    "case_and_punctuation": (["Halo, apa kabar?"], ["HALO apa kabar!"]),
    "reduplication": (["anak-anak bermain di taman"], ["anak anak bermain di taman"]),
    "reduplication_joined": (["anak-anak bermain"], ["anakanak bermain"]),
    "vowel_signs": (["किताब"], ["कताब"]),
    "empty_hypothesis": (["terima kasih banyak", "selamat pagi"], ["", "selamat pagi"]),
    "insertions": (["we agree"], ["we do not really agree"]),
    "total_miss": (["tidak", "saya sudah makan"], ["iya betul", "saya sudah makan"]),
    "word_boundary": (["kerja sama itu penting"], ["kerjasama itu penting"]),
}
