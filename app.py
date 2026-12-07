
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# ==========================================
# 1. KONFIGURACJA APLIKACJI STREAMLIT
# ==========================================

st.set_page_config(
    page_title="Świąteczna kartka",
    page_icon="🎅",
    layout="centered"
)

st.title("🎅 Świąteczna kartka z życzeniami")
st.write("Stwórz własną, spersonalizowaną kartkę świąteczną!")

# Pole imienia
imie = st.text_input(
    "Podaj swoje imię:",
    value="",
    placeholder="Wpisz imię"
)

# Suwak liczby płatków śniegu
liczba_platkow = st.slider(
    "Wybierz liczbę płatków śniegu:",
    min_value=0,
    max_value=200,
    value=60,
    step=1
)

# Wybór koloru tła
kolor_tla = st.color_picker(
    "Wybierz kolor tła:",
    value="#102A43"
)

# Spersonalizowane życzenia
if imie.strip():
    zyczenia = f"Wesołych Świąt, {imie.strip()}!"
else:
    zyczenia = "Wesołych Świąt!"

st.subheader(f"🎄 {zyczenia}")
st.write("Dużo zdrowia, radości, szczęścia i świątecznej magii!")

# ==========================================
# 2. USTAWIENIA RYSUNKU
# ==========================================

fig, ax = plt.subplots(figsize=(9, 10))

# Kolor tła wybrany przez użytkownika
ax.set_facecolor(kolor_tla)
fig.patch.set_facecolor(kolor_tla)

# Zakres osi
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)

# Wyłączenie osi
ax.axis("off")

# Stałe ziarno losowania zapewnia stabilny układ
# gwiazd i płatków podczas zmiany ustawień
random.seed(42)

# ==========================================
# 3. FUNKCJA RYSUJĄCA PŁATKI ŚNIEGU
# ==========================================

def rysuj_snieg(x, y, rozmiar):
    """Rysuje pojedynczy płatek śniegu."""
    ax.text(
        x, y, "*",
        fontsize=rozmiar,
        color="white",
        ha="center",
        va="center"
    )

# ==========================================
# 4. ŚWIĄTECZNE TŁO
# ==========================================

# Księżyc
ksiezyc = patches.Circle(
    (8.5, 10.5), 0.6,
    color="#FFD166"
)
ax.add_patch(ksiezyc)

# Gwiazdki na niebie
for i in range(25):
    x = random.uniform(0.3, 9.7)
    y = random.uniform(7.5, 11.8)

    if i % 2 == 0:
        ax.scatter(x, y, color="#FFD166", s=20)
    else:
        ax.scatter(x, y, color="white", s=10)

# Śnieg na ziemi
ziemia = patches.Rectangle(
    (0, 0), 10, 2,
    color="#EAF6FF"
)
ax.add_patch(ziemia)

# ==========================================
# 5. RYSOWANIE BAŁWANA
# ==========================================

# Dolna kula bałwana
dolna_kula = patches.Circle(
    (5, 2.8), 1.65,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(dolna_kula)

# Środkowa kula bałwana
srodkowa_kula = patches.Circle(
    (5, 5.3), 1.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(srodkowa_kula)

# Głowa bałwana
glowa = patches.Circle(
    (5, 7.4), 0.95,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(glowa)

# ==========================================
# 6. CZAPKA MIKOŁAJA
# ==========================================

# Czerwona część czapki
czapka = patches.Polygon(
    [(4.15, 8.05), (4.35, 9.7),
     (6.2, 8.2), (5.9, 8.05)],
    closed=True,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(czapka)

# Biały pompon
pompon = patches.Circle(
    (4.35, 9.7), 0.18,
    color="white"
)
ax.add_patch(pompon)

# Białe obszycie czapki
obszycie = patches.Rectangle(
    (4.05, 7.95), 1.95, 0.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=1
)
ax.add_patch(obszycie)

# ==========================================
# 7. TWARZ BAŁWANA
# ==========================================

# Oczy
for x in [4.65, 5.35]:
    oko = patches.Circle(
        (x, 7.55), 0.09,
        color="black"
    )
    ax.add_patch(oko)

# Nos z marchewki
nos = patches.Polygon(
    [(5, 7.3), (5, 7.05), (5.9, 7.25)],
    closed=True,
    facecolor="#FF8C00",
    edgecolor="#D2691E",
    linewidth=2
)
ax.add_patch(nos)

# Uśmiech
for x, y in [(4.65, 6.95), (4.85, 6.82),
             (5.1, 6.78), (5.35, 6.85)]:
    usmiech = patches.Circle(
        (x, y), 0.045,
        color="black"
    )
    ax.add_patch(usmiech)

# ==========================================
# 8. GUZIKI
# ==========================================

for y in [5.6, 5.1, 4.6, 3.8, 3.2, 2.6]:
    guzik = patches.Circle(
        (5, y), 0.11,
        facecolor="#222222",
        edgecolor="#FFD166",
        linewidth=1
    )
    ax.add_patch(guzik)

# ==========================================
# 9. SZALIK
# ==========================================

# Główna część szalika
szalik = patches.Rectangle(
    (4.05, 6.15), 1.9, 0.3,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik)

# Zwisająca część szalika
szalik_zwis = patches.Rectangle(
    (5.55, 5.35), 0.3, 0.95,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik_zwis)

# Frędzle szalika
for y in [5.4, 5.55]:
    ax.plot(
        [5.55, 5.85], [y, y - 0.15],
        color="#FFD166",
        linewidth=2
    )

# ==========================================
# 10. RĘCE Z GAŁĘZI
# ==========================================

# Lewa ręka
ax.plot(
    [3.9, 2.8, 2.3], [5.5, 6.0, 6.4],
    color="#704214",
    linewidth=5
)

# Prawa ręka
ax.plot(
    [6.1, 7.2, 7.7], [5.5, 6.0, 6.4],
    color="#704214",
    linewidth=5
)

# Dodatkowe gałązki
ax.plot(
    [2.8, 2.5], [6.0, 6.4],
    color="#704214",
    linewidth=3
)

ax.plot(
    [7.2, 7.5], [6.0, 6.4],
    color="#704214",
    linewidth=3
)

# ==========================================
# 11. PŁATKI ŚNIEGU
# ==========================================

# Liczba płatków zależy od wartości suwaka
for i in range(liczba_platkow):
    x = random.uniform(0, 10)
    y = random.uniform(0, 12)
    rozmiar = random.randint(10, 22)

    if y > 8:
        rozmiar += 5

    rysuj_snieg(x, y, rozmiar)

# ==========================================
# 12. NAPIS ŚWIĄTECZNY
# ==========================================

ax.text(
    5, 11.3,
    zyczenia.upper(),
    fontsize=22,
    color="#FFD166",
    fontweight="bold",
    ha="center",
    wrap=True
)

ax.text(
    5, 0.7,
    "Magicznych i śnieżnych Świąt!",
    fontsize=13,
    color="#102A43",
    fontweight="bold",
    ha="center"
)

# ==========================================
# 13. WYŚWIETLENIE RYSUNKU W STREAMLIT
# ==========================================

st.pyplot(fig)

# Zwolnienie pamięci po wyświetleniu rysunku
plt.close(fig)

st.caption("🎄 Stworzono za pomocą Streamlit i Matplotlib.")
