
KAMTARIN = 0
BISHTARIN = 20
TOL_KHAT = 42


def check_nam(nam):
    """Barresi mikone nam sahih bashe"""
    if nam == "":
        return False

    nam_bedone_fasele = nam.replace(" ", "")
    return nam_bedone_fasele.isalpha()


def khondan_nomre(soal):
    while True:
        nomre = input(soal).strip()

        if nomre.isdecimal():
            nomre = int(nomre)

            if KAMTARIN <= nomre <= BISHTARIN:
                return nomre
            else:
                print("Nomre bayad bein 0 ta 20 bashe.")
        else:
            print("Faghat adad sahih vared konid.")


def tashkhis_harf(moadel):
    """Tashkhis grade bar asase moadel"""
    if moadel >= 17:
        return "A"
    elif moadel >= 14:
        return "B"
    elif moadel >= 10:
        return "C"
    else:
        return "F"


def namayesh_natije(jadval, shomar, jam_kol,
                    ghabol, barandeh, bala_tarin,
                    a_ha, b_ha, c_ha, f_ha):

    moadel_kelas = round(jam_kol / (shomar * 3), 2)

    print()
    print("*" * TOL_KHAT)
    print("CLASS REPORT CARD".center(TOL_KHAT))
    print("*" * TOL_KHAT)

    print(f"| {'Student':<16} | {'Avg':^7} | {'Grade':^5} |")
    print("-" * TOL_KHAT)

    print(jadval, end="")

    print("*" * TOL_KHAT)
    print("Total students:", shomar)
    print("Class average:", moadel_kelas)
    print("Best student:", barandeh, "(", bala_tarin, ")")
    print("Passed students:", ghabol)
    print(f"A: {a_ha} | B: {b_ha} | C: {c_ha} | F: {f_ha}")
    print("*" * TOL_KHAT)


def main():

    jadval = ""
    shomar = 0
    jam_kol = 0
    ghabol = 0
    barandeh = ""
    bala_tarin = -1

    a_ha = 0
    b_ha = 0
    c_ha = 0
    f_ha = 0

    print("*" * TOL_KHAT)
    print("CLASS REPORT CARD".center(TOL_KHAT))
    print("*" * TOL_KHAT)

    while True:
        print()
        nam = input("Student name: ").strip()

        if nam == "end":
            break

        if not check_nam(nam):
            print("Invalid name. Try again.")
            continue

        nam = nam.title()

        nom_1 = khondan_nomre("Score 1 (0-20): ")
        nom_2 = khondan_nomre("Score 2 (0-20): ")
        nom_3 = khondan_nomre("Score 3 (0-20): ")

        jam_nomre = nom_1 + nom_2 + nom_3
        moadel = round(jam_nomre / 3, 2)

        grade_harf = tashkhis_harf(moadel)

        print("-->", nam, "| avg:", moadel, "| grade:", grade_harf)

        jadval += f"| {nam[:16]:<16} | {moadel:^7} | {grade_harf:^5} |\n"

        shomar += 1
        jam_kol += jam_nomre

        if moadel >= 10:
            ghabol += 1

        if moadel > bala_tarin:
            bala_tarin = moadel
            barandeh = nam

        if grade_harf == "A":
            a_ha += 1
        elif grade_harf == "B":
            b_ha += 1
        elif grade_harf == "C":
            c_ha += 1
        else:
            f_ha += 1

    if shomar == 0:
        print("No students were recorded.")
    else:
        namayesh_natije(
            jadval, shomar, jam_kol,
            ghabol, barandeh, bala_tarin,
            a_ha, b_ha, c_ha, f_ha
        )


main()
