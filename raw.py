from math import sqrt

datasetPerbandingan = [
    [1,1,1,1,0,0,0,0,0],
    [0,0,1,1,1,0,1,0,0],
    [0,0,0,1,0,0,1,1,1]
]

pbaru = [1,0,1,1,0,0,0,1,0]


def distanceMeasure():
    temp = []
    hasil = []
    hasil_distance = []
    for i in range(len(datasetPerbandingan)):
        for a in range(len(datasetPerbandingan[i])):
            d = pow((pbaru[a] - datasetPerbandingan[i][a]), 2)
            temp.append(d)
        hasil.append(sum(temp))
        temp.clear()
        hasil_distance.append(sqrt(hasil[i]))
    return hasil_distance

def cosineSimilarity():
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

print(distanceMeasure())
print(cosineSimilarity())