absen = input().split()
submit = input().split()

absen_set = set(absen)
submit_set = set(submit)

belum_submit = absen_set - submit_set
jumlah_yangblom = len(belum_submit)
jumlah_yangudh = len(submit_set)

print("Submmited: ", jumlah_yangudh)
print("Not submitted: ", jumlah_yangblom)

for number in absen_set:
    if number not in submit_set:
        print(number)
