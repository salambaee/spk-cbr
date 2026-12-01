from math import sqrt
import streamlit as st

st.set_page_config(page_title="Simulasi Kemiripan Gejala", layout="centered")
st.title("Simulasi Perhitungan Kemiripan")
st.write("Pilih gejala yang aktif pada data baru, lalu lihat perbandingan jarak dan kemiripannya.")


datasetPerbandingan = [
    [1,1,1,1,0,0,0,0,0],
    [0,0,1,1,1,0,1,0,0],
    [0,0,0,1,0,0,1,1,1]
]

namaData = ["Pertussis Ringan", "Pertussis Akut", "Pertussis Subakut atau Kronis"]
kodeGejala = ["Hidung Meler", "Bersin-bersin", "Demam serta merasa pengap", "Batuk yang keras dengan tarikan napas awal yang panjang melalui mulut", "Terdengar seperti mau muntah", "Mata merah dan berair", "Menyebabkan wajah berwarna merah atau biru", "Menyebabkan kelelahan yang ekstrem", "Suara tinggi melengking saat menarik napas"]

st.subheader("Input data baru")
pbaru = []
cols = st.columns(3)

for idx, kode in enumerate(kodeGejala):
    with cols[idx % 3]:
        aktif = st.checkbox(kode, value=False)
        pbaru.append(1 if aktif else 0)

st.caption(f"`{pbaru}`")


def hitung_euclidean(baru, dataset):
    hasil = []
    for baris in dataset:
        selisih_kuadrat = sum((baru[a] - baris[a]) ** 2 for a in range(len(baris)))
        hasil.append(sqrt(selisih_kuadrat))
    return hasil

def hitung_cosine(baru, dataset):
    hasilSimilarity = []

    for i in range(len(datasetPerbandingan)):
        temp = []
        magnitudeBaru = 0
        magnitudeDataset = 0
        for a in range(len(datasetPerbandingan[i])):
            b = pbaru[a] * datasetPerbandingan[i][a]
            temp.append(b)
            magnitudeBaru += pow(pbaru[a], 2)
            magnitudeDataset += pow(datasetPerbandingan[i][a], 2)

        pembilang = sum(temp)
        penyebut = sqrt(magnitudeBaru) * sqrt(magnitudeDataset)
        if penyebut == 0:
            similarity = 0
        else:
            similarity = pembilang / penyebut
        hasilSimilarity.append(similarity)

    return hasilSimilarity

# def hitung_cosine(baru, dataset):
#     hasil = []
#     mag_baru = sqrt(sum(x ** 2 for x in baru))
#     for baris in dataset:
#         dot = sum(baru[a] * baris[a] for a in range(len(baris)))
#         mag_data = sqrt(sum(x ** 2 for x in baris))
#         penyebut = mag_baru * mag_data
#         hasil.append(0.0 if penyebut == 0 else dot / penyebut)
#     return hasil

metode = st.radio(
    "Pilih metode yang ingin ditampilkan:",
    ["Keduanya", "Euclidean Distance", "Cosine Similarity"],
    horizontal=True,
)

jarak = hitung_euclidean(pbaru, datasetPerbandingan)
kemiripan = hitung_cosine(pbaru, datasetPerbandingan)

rows = []
for i in range(len(namaData)):
    row = {"Referensi": namaData[i]}
    if metode in ("Keduanya", "Euclidean Distance"):
        row["Euclidean Distance"] = round(jarak[i], 4)
    if metode in ("Keduanya", "Cosine Similarity"):
        row["Cosine Similarity"] = round(kemiripan[i], 4)
    rows.append(row)

st.subheader("Hasil Perhitungan")
st.dataframe(rows, use_container_width=True, hide_index=True)

terdekat_idx = jarak.index(min(jarak))
termirip_idx = kemiripan.index(max(kemiripan))

c1, c2 = st.columns(2)
c1.metric("Jarak Terdekat (Euclidean)", namaData[terdekat_idx])
c2.metric("Kemiripan Tertinggi (Cosine)", namaData[termirip_idx])


































# def distanceMeasure():
#     temp = []
#     hasil = []
#     hasil_distance = []
#     for i in range(len(datasetPerbandingan)):
#         for a in range(len(datasetPerbandingan[i])):
#             d = pow((pbaru[a] - datasetPerbandingan[i][a]), 2)
#             temp.append(d)
#         hasil.append(sum(temp))
#         temp.clear()
#         hasil_distance.append(sqrt(hasil[i]))
#     return hasil_distance

# def cosineSimilarity():
#     hasilSimilarity = []

#     for i in range(len(datasetPerbandingan)):
#         temp = []
#         magnitudeBaru = 0
#         magnitudeDataset = 0
#         for a in range(len(datasetPerbandingan[i])):
#             b = pbaru[a] * datasetPerbandingan[i][a]
#             temp.append(b)
#             magnitudeBaru += pow(pbaru[a], 2)
#             magnitudeDataset += pow(datasetPerbandingan[i][a], 2)

#         pembilang = sum(temp)
#         penyebut = sqrt(magnitudeBaru) * sqrt(magnitudeDataset)
#         if penyebut == 0:
#             similarity = 0
#         else:
#             similarity = pembilang / penyebut
#         hasilSimilarity.append(similarity)

#     return hasilSimilarity

# print(distanceMeasure())
# print(cosineSimilarity())

