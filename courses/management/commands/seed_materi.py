from django.core.management.base import BaseCommand
from courses.models import Module, Lesson
from challenges.models import Challenge, TestCase

DATA_KURIKULUM = [
    {
        "order": 1,
        "title": "Dasar C++ & Syntax Awal",
        "description": "Kenalan pertama dengan C++, struktur program, input/output, variabel, dan operator hitung.",
        "lessons": [
            {
                "order": 1,
                "slug": "dasar-cpp-dan-syntax",
                "title": "Pengenalan C++, Variabel, dan Input/Output",
                "content": """## Kenapa Belajar C++?
Bayangkan komputer seperti asisten yang sangat cepat, tapi **harus diberi instruksi super jelas**. C++ adalah salah satu bahasa tercepat di dunia — dipakai di game engine (Unreal Engine), sistem operasi, hingga kompetisi pemrograman.

## Struktur Wajib Program C++
Setiap program C++ punya kerangka dasar seperti ini:

\x60\x60\x60cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Halo, selamat belajar C++!" << endl;
    return 0;
}
\x60\x60\x60

**Penjelasan singkat untuk pemula:**
* `#include <iostream>` → Memanggil alat agar kita bisa menampilkan teks (`cout`) dan menerima ketikan (`cin`).
* `using namespace std;` → Biar kita cukup menulis `cout`, tidak perlu repot menulis `std::cout`.
* `int main() { ... }` → Pintu masuk utama. Semua perintah di dalam kurung kurawal `{}` dijalankan dari atas ke bawah.
* `;` (titik koma) → Tanda titik di akhir setiap perintah. **Jangan sampai lupa!**

## Variabel & Tipe Data
Variabel itu seperti **kotak penyimpanan berlabel**. Jenis kotaknya harus sesuai isinya:
* `int` → Bilangan bulat (contoh: `10`, `-5`, `2026`)
* `double` → Bilangan desimal (contoh: `3.14`, `85.5`)
* `char` → Satu karakter/huruf (contoh: `'A'`)
* `string` → Teks atau kalimat (contoh: `"Bran"`)
* `bool` → Benar atau salah (`true` / `false`)

## Menerima Input dari User (`cin`)
\x60\x60\x60cpp
#include <iostream>
using namespace std;

int main() {
    string nama;
    int umur;

    cout << "Masukkan nama: ";
    cin >> nama;
    cout << "Masukkan umur: ";
    cin >> umur;

    cout << "Halo " << nama << ", umurmu " << umur << " tahun!" << endl;
    return 0;
}
\x60\x60\x60
""",
                "challenge": {
                    "title": "Kalkulator Luas Persegi Panjang",
                    "instructions": "Buat program C++ yang menerima 2 input bilangan bulat: panjang dan lebar (dipisah spasi atau enter), lalu cetak hasil luasnya (panjang * lebar).",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int panjang, lebar;\n    // Baca input panjang dan lebar, lalu cetak luasnya\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "5 4", "output": "20"},
                        {"input": "10 3", "output": "30"},
                    ],
                },
            }
        ],
    },
    {
        "order": 2,
        "title": "Percabangan pada C++",
        "description": "Membuat program bisa mengambil keputusan sendiri menggunakan if, else if, else, dan switch.",
        "lessons": [
            {
                "order": 1,
                "slug": "percabangan-cpp",
                "title": "Mengambil Keputusan dengan If-Else dan Switch",
                "content": """## Apa Itu Percabangan?
Di dunia nyata kita sering berpikir: *"Kalau hujan, aku bawa payung. Kalau tidak, aku jalan biasa."*
Di C++, logika memilih jalan seperti ini disebut **percabangan**.

## 1. Menggunakan `if`, `else if`, dan `else`
\x60\x60\x60cpp
#include <iostream>
using namespace std;

int main() {
    int nilai = 82;

    if (nilai >= 85) {
        cout << "Grade A" << endl;
    } else if (nilai >= 70) {
        cout << "Grade B" << endl;
    } else {
        cout << "Perlu belajar lagi!" << endl;
    }
    return 0;
}
\x60\x60\x60

## Operator Perbandingan & Logika
* `==` (sama dengan — **ingat, pakai dua tanda sama dengan!**)
* `!=` (tidak sama dengan)
* `>`, `<`, `>=`, `<=` (lebih besar / lebih kecil)
* `&&` (**DAN** — kedua syarat harus benar)
* `||` (**ATAU** — cukup salah satu syarat benar)

## 2. Menggunakan `switch-case`
Cocok kalau pilihan sudah pasti (seperti menu angka 1, 2, 3):
\x60\x60\x60cpp
int pilihan = 2;
switch (pilihan) {
    case 1:
        cout << "Menu Nasi Goreng";
        break;
    case 2:
        cout << "Menu Mie Ayam";
        break;
    default:
        cout << "Menu tidak tersedia";
}
\x60\x60\x60
Jangan lupa `break;` di tiap `case` agar program tidak kebablasan ke bawah!
""",
                "challenge": {
                    "title": "Cek Bilangan Ganjil atau Genap",
                    "instructions": "Terima 1 input bilangan bulat N. Jika N habis dibagi 2, cetak 'GENAP'. Jika tidak, cetak 'GANJIL' (huruf kapital semua, tanpa tanda kutip).",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int n;\n    cin >> n;\n    // Cek apakah n genap atau ganjil\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "8", "output": "GENAP"},
                        {"input": "7", "output": "GANJIL"},
                    ],
                },
            }
        ],
    },
    {
        "order": 3,
        "title": "Looping (Perulangan) pada C++",
        "description": "Menjalankan perintah berulang-ulang secara otomatis tanpa menulis kode yang sama berkali-kali.",
        "lessons": [
            {
                "order": 1,
                "slug": "looping-cpp",
                "title": "Mengulang Perintah dengan For, While, dan Do-While",
                "content": """## Kenapa Butuh Looping?
Bayangkan disuruh mencetak angka 1 sampai 100. Kalau menulis `cout` sebanyak 100 baris, tangan bisa pegal! Dengan **Looping**, cukup 3 baris kode.

## 1. Perulangan `for` (Jumlah Ulang Sudah Jelas)
\x60\x60\x60cpp
#include <iostream>
using namespace std;

int main() {
    // Mulai dari i = 1; jalan selama i <= 5; tiap putaran i ditambah 1
    for (int i = 1; i <= 5; i++) {
        cout << "Putaran ke-" << i << endl;
    }
    return 0;
}
\x60\x60\x60

## 2. Perulangan `while` (Ulang Selama Syarat Masih Benar)
\x60\x60\x60cpp
int nyawa = 3;
while (nyawa > 0) {
    cout << "Masih bermain! Sisa nyawa: " << nyawa << endl;
    nyawa--; // kurangi nyawa biar tidak muter selamanya (infinite loop)
}
\x60\x60\x60

## 3. Perulangan `do-while`
Mirip `while`, bedanya perintah di dalamnya **pasti dijalankan minimal 1 kali dulu** baru dicek syaratnya.

## Tips Penting: `break` dan `continue`
* `break;` → Langsung berhenti dan keluar dari loop sekarang juga.
* `continue;` → Lewati putaran saat ini, langsung loncat ke putaran berikutnya.
""",
                "challenge": {
                    "title": "Jumlahkan Angka 1 sampai N",
                    "instructions": "Diberikan 1 bilangan bulat N. Gunakan loop untuk menghitung total penjumlahan 1 + 2 + ... + N, lalu cetak hasilnya.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int n;\n    cin >> n;\n    int total = 0;\n    // Gunakan loop untuk menjumlahkan 1 sampai n\n    \n    cout << total;\n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "5", "output": "15"},
                        {"input": "10", "output": "55"},
                    ],
                },
            }
        ],
    },
    {
        "order": 4,
        "title": "Array (1D & 2D) & String Indexing",
        "description": "Menyimpan banyak data sekaligus di dalam array serta mengolah huruf demi huruf pada string.",
        "lessons": [
            {
                "order": 1,
                "slug": "array-1d-dan-2d",
                "title": "Array 1D & 2D: Min/Max dan Tukar Indeks",
                "content": """## Analogi Array
* **Array 1D** itu seperti **deretan loker bernomor**. Ingat aturan emas pemrograman: **nomor indeks selalu dimulai dari 0**, bukan 1!
* **Array 2D** itu seperti **kursi bioskop atau tabel Excel** yang punya baris dan kolom.

## Contoh Array 1D: Mencari Nilai Tertinggi & Terendah
\x60\x60\x60cpp
#include <iostream>
using namespace std;

int main() {
    int nilai[5] = {75, 92, 60, 88, 95};
    int tertinggi = nilai[0];
    int terendah = nilai[0];

    for (int i = 1; i < 5; i++) {
        if (nilai[i] > tertinggi) tertinggi = nilai[i];
        if (nilai[i] < terendah) terendah = nilai[i];
    }

    cout << "Tertinggi: " << tertinggi << endl;
    cout << "Terendah : " << terendah << endl;
    return 0;
}
\x60\x60\x60

## Menukar Isi Dua Indeks (Swap)
Kalau kamu mau menukar isi gelas kopi dan gelas teh, kamu butuh **1 gelas kosong bantuan (`temp`)**:
\x60\x60\x60cpp
int temp = nilai[0];
nilai[0] = nilai[4];
nilai[4] = temp;
\x60\x60\x60

## Contoh Array 2D (Matriks 2x3)
\x60\x60\x60cpp
int matriks[2][3] = {
    {1, 2, 3},
    {4, 5, 6}
};
// Mengakses baris ke-1, kolom ke-2 (hasilnya: 6)
cout << matriks[1][2] << endl;
\x60\x60\x60
""",
                "challenge": {
                    "title": "Cari Nilai Terbesar di Array",
                    "instructions": "Baris pertama input adalah jumlah elemen N. Baris kedua berisi N bilangan bulat. Cetak satu angka yaitu nilai paling besar di dalam array tersebut.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int n;\n    cin >> n;\n    int arr[100];\n    for (int i = 0; i < n; i++) cin >> arr[i];\n    \n    // Cari dan cetak nilai terbesar\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "5\n12 45 7 89 23", "output": "89"},
                        {"input": "3\n-5 -2 -10", "output": "-2"},
                    ],
                },
            },
            {
                "order": 2,
                "slug": "string-indexing-dan-palindrom",
                "title": "String Indexing: Akses Char, Huruf Besar/Kecil & Palindrom",
                "content": """## String Sebenarnya Adalah Array Huruf!
Kata `"HALO"` di C++ disimpan persis seperti loker:
* `kata[0]` = `'H'`
* `kata[1]` = `'A'`
* `kata[2]` = `'L'`
* `kata[3]` = `'O'`

Kita bisa tahu panjangnya memakai `kata.length()`.

## Mengubah Huruf Jadi Kapital / Kecil Semua
Gunakan `#include <cctype>` agar bisa memakai `toupper()` dan `tolower()`:
\x60\x60\x60cpp
#include <iostream>
#include <cctype>
using namespace std;

int main() {
    string kalimat = "Belajar Cpp Seru";
    for (int i = 0; i < kalimat.length(); i++) {
        kalimat[i] = toupper(kalimat[i]); // ganti tolower() untuk huruf kecil
    }
    cout << kalimat << endl; // Output: BELAJAR CPP SERU
    return 0;
}
\x60\x60\x60

## Cek Palindrom
**Palindrom** adalah kata yang dibaca dari kiri atau kanan hasilnya sama persis (contoh: `katak`, `level`, `radar`).
Caranya: bandingkan huruf paling depan `kata[i]` dengan huruf pasangannya di belakang `kata[panjang - 1 - i]`.

\x60\x60\x60cpp
string kata = "katak";
bool isPalindrom = true;
int n = kata.length();

for (int i = 0; i < n / 2; i++) {
    if (kata[i] != kata[n - 1 - i]) {
        isPalindrom = false;
        break;
    }
}
cout << (isPalindrom ? "PALINDROM" : "BUKAN") << endl;
\x60\x60\x60
""",
                "challenge": {
                    "title": "Detektor Kata Palindrom",
                    "instructions": "Terima 1 input kata (tanpa spasi, huruf kecil semua). Cetak 'PALINDROM' jika kata tersebut palindrom, atau 'BUKAN' jika tidak.",
                    "starter_code": "#include <iostream>\n#include <string>\nusing namespace std;\n\nint main() {\n    string s;\n    cin >> s;\n    // Cek apakah s palindrom\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "katak", "output": "PALINDROM"},
                        {"input": "coding", "output": "BUKAN"},
                    ],
                },
            },
        ],
    },
    {
        "order": 5,
        "title": "Linear Search & Binary Search",
        "description": "Dua teknik utama untuk mencari data di dalam array secara efisien.",
        "lessons": [
            {
                "order": 1,
                "slug": "linear-dan-binary-search",
                "title": "Mencari Data: Linear Search vs Binary Search",
                "content": """## 1. Linear Search (Cek Satu per Satu)
Bayangkan kamu mencari kunci di 10 laci yang berantakan. Kamu harus membukanya **satu per satu dari indeks 0 sampai ujung**.

\x60\x60\x60cpp
int linearSearch(int arr[], int n, int target) {
    for (int i = 0; i < n; i++) {
        if (arr[i] == target) return i; // ketemu di indeks i
    }
    return -1; // tidak ketemu
}
\x60\x60\x60
* **Kelebihan:** Data tidak perlu urut.
* **Kekurangan:** Lambat kalau datanya jutaan.

## 2. Binary Search (Belah Tengah Seperti Kamus!)
Saat mencari kata di kamus, kita langsung buka **bagian tengah**. Kalau terlalu besar, cari ke kiri; kalau terlalu kecil, cari ke kanan.
> **Syarat Wajib Binary Search:** Data di array **HARUS SUDAH TERURUT**!

\x60\x60\x60cpp
int binarySearch(int arr[], int n, int target) {
    int kiri = 0, kanan = n - 1;
    while (kiri <= kanan) {
        int tengah = (kiri + kanan) / 2;
        if (arr[tengah] == target) {
            return tengah; // ketemu!
        } else if (arr[tengah] < target) {
            kiri = tengah + 1; // cari di sisi kanan
        } else {
            kanan = tengah - 1; // cari di sisi kiri
        }
    }
    return -1;
}
\x60\x60\x60
""",
                "challenge": {
                    "title": "Cari Indeks Target (Binary Search)",
                    "instructions": "Input baris 1: N dan target. Baris 2: N angka yang sudah terurut naik. Cetak indeks tempat target ditemukan (mulai dari 0), atau cetak -1 jika tidak ada.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int n, target;\n    cin >> n >> target;\n    int arr[100];\n    for (int i = 0; i < n; i++) cin >> arr[i];\n    \n    // Implementasikan Binary Search di sini\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "5 30\n10 20 30 40 50", "output": "2"},
                        {"input": "4 99\n5 10 15 20", "output": "-1"},
                    ],
                },
            }
        ],
    },
    {
        "order": 6,
        "title": "Bubble Sort & Selection Sort",
        "description": "Cara mengurutkan data dari terkecil ke terbesar dengan algoritma sorting dasar.",
        "lessons": [
            {
                "order": 1,
                "slug": "bubble-sort-dan-selection-sort",
                "title": "Mengurutkan Data: Bubble Sort & Selection Sort",
                "content": """## 1. Bubble Sort (Gelembung Naik ke Belakang)
Bandingkan 2 angka yang bersebelahan. Jika yang kiri lebih besar dari yang kanan, **tukar posisinya**. Ulangi terus sampai semua angka terbesar mengapung ke paling belakang.

\x60\x60\x60cpp
for (int i = 0; i < n - 1; i++) {
    for (int j = 0; j < n - 1 - i; j++) {
        if (arr[j] > arr[j + 1]) {
            int temp = arr[j];
            arr[j] = arr[j + 1];
            arr[j + 1] = temp;
        }
    }
}
\x60\x60\x60

## 2. Selection Sort (Pilih Paling Kecil, Taruh Depan)
Cari posisi angka **paling kecil** di seluruh sisa array, lalu langsung tukar ke posisi paling depan.

\x60\x60\x60cpp
for (int i = 0; i < n - 1; i++) {
    int idxMin = i;
    for (int j = i + 1; j < n; j++) {
        if (arr[j] < arr[idxMin]) {
            idxMin = j;
        }
    }
    int temp = arr[i];
    arr[i] = arr[idxMin];
    arr[idxMin] = temp;
}
\x60\x60\x60
""",
                "challenge": {
                    "title": "Urutkan Nilai dari Terkecil",
                    "instructions": "Input baris 1: N. Baris 2: N angka acak. Urutkan angka tersebut dari terkecil ke terbesar (gunakan Bubble Sort atau Selection Sort) lalu cetak dipisahkan 1 spasi.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nint main() {\n    int n;\n    cin >> n;\n    int arr[100];\n    for (int i = 0; i < n; i++) cin >> arr[i];\n    \n    // Urutkan array lalu cetak dipisah spasi\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "5\n5 1 4 2 8", "output": "1 2 4 5 8"},
                        {"input": "4\n10 3 7 1", "output": "1 3 7 10"},
                    ],
                },
            }
        ],
    },
    {
        "order": 7,
        "title": "Function & Reference",
        "description": "Membungkus kode agar rapi dipakai ulang dan memahami cara mengubah variabel asli lewat tanda &.",
        "lessons": [
            {
                "order": 1,
                "slug": "function-dan-reference",
                "title": "Membuat Function & Rahasia Pass by Reference (&)",
                "content": """## Apa Itu Function?
Function itu seperti **mesin pembuat jus**. Daripada tiap haus kamu merakit blender dari nol, cukup buat 1 mesin (function) lalu panggil kapan pun kamu butuh.

### 1. Function `void` (Hanya Menjalankan Tugas) vs Return Value
\x60\x60\x60cpp
void sapa(string nama) {
    cout << "Halo, " << nama << "!" << endl;
}

int tambah(int a, int b) {
    return a + b; // mengembalikan hasil perhitungan
}
\x60\x60\x60

## 2. Pass by Value vs Pass by Reference (`&`)
Ini bagian paling penting!
* **Pass by Value (tanpa `&`):** Kamu mengirim **fotokopi** variabel. Kalau diubah di dalam function, **variabel aslinya TIDAK ikut berubah**.
* **Pass by Reference (pakai `&`):** Kamu mengirim **dokumen aslinya**. Kalau diubah di dalam function, **variabel aslinya IKUT BERUBAH**.

\x60\x60\x60cpp
#include <iostream>
using namespace std;

void tukar(int &a, int &b) {
    int temp = a;
    a = b;
    b = temp;
}

int main() {
    int x = 10, y = 25;
    tukar(x, y);
    cout << x << " " << y << endl; // Output: 25 10 (berubah beneran!)
    return 0;
}
\x60\x60\x60
""",
                "challenge": {
                    "title": "Gandakan Nilai Pakai Reference",
                    "instructions": "Buat fungsi void gandakan(int &x) yang mengalikan x dengan 2. Di main(), baca 1 angka input, panggil gandakan(), lalu cetak angka tersebut.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nvoid gandakan(int &x) {\n    // Ubah nilai asli x menjadi 2 kali lipat\n}\n\nint main() {\n    int angka;\n    cin >> angka;\n    gandakan(angka);\n    cout << angka;\n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "7", "output": "14"},
                        {"input": "25", "output": "50"},
                    ],
                },
            }
        ],
    },
    {
        "order": 8,
        "title": "Rekursi (Menara Hanoi) & Struct",
        "description": "Memecah masalah besar lewat fungsi yang memanggil dirinya sendiri serta mengelompokkan data dengan Struct.",
        "lessons": [
            {
                "order": 1,
                "slug": "rekursi-menara-hanoi",
                "title": "Rekursi & Studi Kasus Menara Hanoi",
                "content": """## Apa Itu Rekursi?
**Rekursi** adalah fungsi yang **memanggil dirinya sendiri** untuk menyelesaikan masalah yang lebih kecil.
Analogi gampangnya: seperti membuka **boneka Rusia (Matryoshka)** — tiap dibuka ada boneka yang lebih kecil, sampai ketemu boneka paling kecil lalu kita berhenti.

Dua syarat wajib rekursi:
1. **Base Case:** Kondisi berhenti (rem biar tidak *error / stack overflow*).
2. **Recursive Case:** Memanggil fungsi dirinya sendiri menuju *base case*.

## Bedah Kasus: Menara Hanoi
Kita punya `N` cakram di **Tiang A**, mau dipindahkan semua ke **Tiang C** lewat **Tiang B** (bantuan).
**Aturannya:**
1. Cuma boleh pindah 1 cakram sekali jalan.
2. Cakram besar **tidak boleh** menindih cakram kecil.

**Pola Pikir Rekursifnya:**
1. Pindahkan `N - 1` cakram teratas dari **Asal** ke **Bantuan**.
2. Pindahkan cakram terbesar (cakram `N`) langsung dari **Asal** ke **Tujuan**.
3. Pindahkan `N - 1` cakram tadi dari **Bantuan** ke **Tujuan**.

\x60\x60\x60cpp
#include <iostream>
using namespace std;

void hanoi(int n, char asal, char bantuan, char tujuan) {
    // Base Case: kalau tinggal 1 cakram, langsung pindahkan
    if (n == 1) {
        cout << "Pindah cakram 1 dari " << asal << " ke " << tujuan << endl;
        return;
    }
    // 1. Pindahkan n-1 cakram ke tiang bantuan
    hanoi(n - 1, asal, tujuan, bantuan);
    // 2. Pindahkan cakram terbesar ke tujuan
    cout << "Pindah cakram " << n << " dari " << asal << " ke " << tujuan << endl;
    // 3. Pindahkan n-1 cakram dari bantuan ke tujuan
    hanoi(n - 1, bantuan, asal, tujuan);
}

int main() {
    hanoi(3, 'A', 'B', 'C');
    return 0;
}
\x60\x60\x60
""",
                "challenge": {
                    "title": "Simulasi Langkah Menara Hanoi",
                    "instructions": "Terima input bilangan bulat N (jumlah cakram). Cetak seluruh langkah pemindahan dari tiang A ke C lewat B dengan format persis: 'Pindah cakram X dari Y ke Z' (tiap langkah di baris baru).",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nvoid hanoi(int n, char asal, char bantuan, char tujuan) {\n    // Tulis logika rekursi Menara Hanoi di sini\n}\n\nint main() {\n    int n;\n    cin >> n;\n    hanoi(n, 'A', 'B', 'C');\n    return 0;\n}\n",
                    "test_cases": [
                        {
                            "input": "2",
                            "output": "Pindah cakram 1 dari A ke B\nPindah cakram 2 dari A ke C\nPindah cakram 1 dari B ke C",
                        }
                    ],
                },
            },
            {
                "order": 2,
                "slug": "mengenal-struct-cpp",
                "title": "Mengelompokkan Data dengan Struct",
                "content": """## Kenapa Butuh `struct`?
Kalau mau menyimpan data siswa (nama, umur, nilai), repot kalau harus bikin banyak variabel terpisah.
`struct` itu seperti **KTP atau Formulir Biodata** — menggabungkan berbagai tipe data berbeda dalam **satu bungkus**!

\x60\x60\x60cpp
#include <iostream>
using namespace std;

struct Siswa {
    string nama;
    int nilai;
};

int main() {
    Siswa s1;
    s1.nama = "Budi";
    s1.nilai = 90;

    cout << s1.nama << " mendapat nilai " << s1.nilai << endl;
    return 0;
}
\x60\x60\x60

## Array of Struct (Menyimpan Banyak Siswa Sekaligus)
\x60\x60\x60cpp
Siswa daftar[2] = {
    {"Budi", 90},
    {"Siti", 95}
};

for (int i = 0; i < 2; i++) {
    cout << daftar[i].nama << ": " << daftar[i].nilai << endl;
}
\x60\x60\x60
Konsep `Array of Struct` ini nanti bakal jadi senjata utamamu saat mengerjakan **Project Akhir**!
""",
                "challenge": {
                    "title": "Cari Siswa Nilai Tertinggi (Struct)",
                    "instructions": "Buat struct Siswa (nama, nilai). Input baris 1: N. N baris berikutnya berisi nama dan nilai (dipisah spasi). Cetak nama siswa dengan nilai paling tinggi.",
                    "starter_code": "#include <iostream>\nusing namespace std;\n\nstruct Siswa {\n    string nama;\n    int nilai;\n};\n\nint main() {\n    int n;\n    cin >> n;\n    Siswa daftar[100];\n    for (int i = 0; i < n; i++) {\n        cin >> daftar[i].nama >> daftar[i].nilai;\n    }\n    \n    // Cari dan cetak nama siswa dengan nilai tertinggi\n    \n    return 0;\n}\n",
                    "test_cases": [
                        {"input": "3\nBudi 80\nSiti 95\nAndi 88", "output": "Siti"},
                    ],
                },
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Mengisi database dengan 8 section materi C++ ramah pemula dan challenge awalnya"

    def handle(self, *args, **kwargs):
        for mod_data in DATA_KURIKULUM:
            module, _ = Module.objects.update_or_create(
                order=mod_data["order"],
                defaults={
                    "title": mod_data["title"],
                    "description": mod_data["description"],
                },
            )

            for les_data in mod_data["lessons"]:
                lesson, _ = Lesson.objects.update_or_create(
                    slug=les_data["slug"],
                    defaults={
                        "module": module,
                        "title": les_data["title"],
                        "content_markdown": les_data["content"].strip(),
                        "order": les_data["order"],
                    },
                )

                ch_data = les_data.get("challenge")
                if ch_data:
                    challenge, _ = Challenge.objects.update_or_create(
                        lesson=lesson,
                        defaults={
                            "title": ch_data["title"],
                            "instructions": ch_data["instructions"],
                            "starter_code": ch_data["starter_code"],
                        },
                    )
                    challenge.test_cases.all().delete()
                    for tc in ch_data["test_cases"]:
                        TestCase.objects.create(
                            challenge=challenge,
                            input_data=tc["input"],
                            expected_output=tc["output"],
                        )

        self.stdout.write(self.style.SUCCESS("Berhasil! 8 Section materi C++ & Challenge sudah masuk ke database."))