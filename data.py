"""
data.py
Data cerita bertema Camelot, dipisah per genre.
"""

DATA_GENRE: dict = {

    "tragedi": {
        "karakter": [
            ("Lancelot", "ksatria terbaik Meja Bundar yang terjebak antara kehormatan dan cinta terlarang"),
            ("Guinevere", "ratu yang cantik dan cerdas, namun menyimpan sebuah rahasia besar"),
            ("Tristan",   "pejuang pengembara dengan masa lalu yang kelam"),
            ("Elaine",    "wanita misterius dari danau yang membawa pesan gaib"),
        ],
        "lokasi": [
            "di tepi danau suci tempat pedang legendaris berasal",
            "di reruntuhan kastil tua yang terbakar oleh perang masa lalu",
            "di medan perang yang dipenuhi kabut dan bisikan arwah",
            "di menara batu tempat ramalan kuno disimpan",
        ],
        "konflik": [
            "dihadapkan pada pilihan antara menyelamatkan raja atau menyelamatkan kerajaan",
            "dikhianati oleh sahabat yang selama ini ia percayai",
            "harus menyembunyikan kebenaran demi menjaga persatuan kerajaan",
            "menyadari bahwa pengorbanannya tidak akan pernah diketahui siapapun",
        ],
        "twist": [
            "Orang yang paling ia cintai ternyata sudah tahu segalanya sejak awal.",
            "Kebenaran datang terlambat — dan tidak ada yang bisa diubah lagi.",
            "Pengkhianatan itu ternyata dilakukan untuk melindunginya.",
        ],
        "ending": [
            "Camelot tetap berdiri, namun hatinya runtuh selamanya.",
            "Kebenaran terungkap, dan satu ksatria mengorbankan dirinya demi kerajaan.",
            "Ia kembali ke Meja Bundar sebagai orang yang sudah berbeda.",
        ],
    },

    "misteri": {
        "karakter": [
            ("Rowena",  "mata-mata istana yang mengetahui terlalu banyak rahasia"),
            ("Merlin",  "penyihir bijaksana yang menyimpan pengetahuan tentang ramalan"),
            ("Percival", "ksatria muda yang mencari arti kesucian dan kebenaran"),
            ("Gawain",  "ksatria setia yang mulai meragukan loyalitasnya sendiri"),
        ],
        "lokasi": [
            "di gua tersembunyi di bawah bukit Avalon",
            "di hutan berkabut yang konon dijaga roh kuno",
            "di menara batu tempat ramalan kuno disimpan",
            "di desa terpencil yang hilang dari peta kerajaan",
        ],
        "konflik": [
            "menemukan bahwa salah satu ksatria Meja Bundar adalah pengkhianat",
            "menyelidiki pengkhianatan yang terjadi di antara para ksatria",
            "menerima pesan dari seseorang yang sudah lama dinyatakan tewas",
            "mendapati semua saksi kunci menghilang sebelum sempat ia temui",
        ],
        "twist": [
            "Petunjuk terbesar justru tersembunyi di tempat paling sering ia lewati.",
            "Orang yang memberinya misi ternyata bagian dari teka-teki itu sendiri.",
            "Semua bukti mengarah ke satu nama yang tidak pernah ia sangka.",
        ],
        "ending": [
            "Rahasia itu dikubur bersama malam, dan dunia tidak pernah mengetahuinya.",
            "Kasus selesai — tapi pertanyaan terbesar tidak pernah terjawab.",
            "Ada hal lebih berbahaya dari kebohongan: kebenaran yang hanya setengah.",
        ],
    },

    "epik": {
        "karakter": [
            ("Arthur",  "raja Camelot yang adil namun menyimpan keraguan akan takdirnya"),
            ("Barata",  "panglima perang yang bangkit setelah pasukannya dihancurkan"),
            ("Kirana",  "pemimpin pemberontakan yang melawan kekaisaran tak terkalahkan"),
            ("Mordred", "pewaris gelap yang akhirnya memilih jalan berbeda dari takdirnya"),
        ],
        "lokasi": [
            "di aula besar istana Camelot tempat Meja Bundar berdiri",
            "di medan perang yang sudah menelan ribuan nyawa sebelum ia tiba",
            "di gerbang kerajaan terakhir yang masih berdiri di ujung dunia",
            "di jantung kekaisaran kuno yang dijaga sesuatu lebih tua dari waktu",
        ],
        "konflik": [
            "memimpin pasukan yang jauh lebih kecil melawan kekuatan yang tampak mustahil",
            "menghentikan ramalan yang meramalkan kehancuran Camelot",
            "harus menyatukan para ksatria yang saling bermusuhan sebelum fajar terakhir",
            "mencari artefak suci yang dapat menyelamatkan kerajaan dari kehancuran",
        ],
        "twist": [
            "Kemenangan datang — tapi bukan dengan cara yang pernah ia bayangkan.",
            "Musuh yang selama ini dilawan ternyata pernah berjuang di sisi yang sama.",
            "Semua peristiwa ini adalah bagian dari rencana Merlin bertahun-tahun lalu.",
        ],
        "ending": [
            "Camelot selamat, tetapi persahabatan para ksatria tidak pernah sama lagi.",
            "Legenda baru lahir dari peristiwa tersebut, dinyanyikan hingga berabad-abad.",
            "Namanya terukir bukan di batu, tapi di ingatan mereka yang masih hidup.",
        ],
    },
}

TEMPLATE_CERITA: list = [
    "{nama}, {deskripsi}, bersumpah setia kepada kerajaan Camelot. "
    "Namun perjalanan takdir membawanya {lokasi}. "
    "Di sanalah ia harus menghadapi kenyataan pahit: {konflik}. "
    "{twist} {ending}",

    "Di aula batu Camelot, nama {nama} dikenal sebagai {deskripsi}. "
    "Takdir berubah saat ia berada {lokasi}. "
    "Segalanya dimulai ketika ia {konflik}. "
    "{twist} {ending}",

    "Para penyair kerajaan pernah menyanyikan kisah {nama}, {deskripsi}. "
    "Namun kisah itu berubah gelap {lokasi}. "
    "Saat itulah ia terjebak dalam peristiwa yang membuatnya harus {konflik}. "
    "{twist} {ending}",
]

GENRE_TERSEDIA: list = ["acak", "tragedi", "misteri", "epik"]