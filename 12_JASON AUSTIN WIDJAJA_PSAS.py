import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
window=tk.Tk()
window.title("Penjualan buku")
window.geometry("500x400")
styling=ttk.Style()
styling.theme_use("clam")
user_datas={}
data_registered_users=[]
orderan=[]
def tampilkan(frame):
    frame.tkraise()

def submitregister():
    global username_user, password_user
    nama_user=nama_entry.get().strip()
    usia_user=usia_entry.get().strip()
    jeniskelamin_user=jeniskelamin_entry.get().strip().upper()
    username_user=usrnm_entry.get().strip().lower()
    password_user=pw_entry.get().strip()
    

    if nama_user=="" or usia_user=="" or jeniskelamin_user=="" or username_user=="" or password_user =="":
        regis_error_messages.configure(text="Inputlah semua data", foreground="red")
        return
    if usia_user.isdigit()==False:
        regis_error_messages.configure(text="Masukan usia dengan angka", foreground="red")
        return
    if jeniskelamin_user=="L":
        gender="Laki-Laki"
    elif jeniskelamin_user=="P":
        gender="Perempuan"
    else:
        regis_error_messages.configure(text="Masukan jenis kelamin hanya L/P")
        return
    user_datas[username_user]={"nama":nama_user,
                               "usia":usia_user,
                               "jenis kelamin":gender,
                               "password":password_user}
    hasil_label.configure(text="Anda Berhasil Registrasi", foreground="green")
    data_registered_users.append(user_datas[username_user])
    nama_entry.delete(0,tk.END)
    usia_entry.delete(0,tk.END)
    jeniskelamin_entry.delete(0,tk.END)
    usrnm_entry.delete(0,tk.END)
    pw_entry.delete(0,tk.END)
    
    
    tampilkan(login_page)

def login():
    usernamedilogin=username_entry.get().strip().lower()
    passworddilogin=password_entry.get().strip()
    user = user_datas.get(usernamedilogin)

    if usernamedilogin == "" or passworddilogin == "":
        login_error_messages.configure(text="Masukan username dan password", foreground="red")
        return

    if not user:
        login_error_messages.configure(text="Username tidak ditemukan", foreground="red")
        return
    if passworddilogin != user["password"]:
        login_error_messages.configure(text="Password salah", foreground="red")
        return
    messagebox.showinfo(title="Info", message=f"Login berhasil, Selamat datang, {username_user}!")
    tampilkan(input_page)

def order():
    global judul_orderan, jumlah_orderan, kategori_orderan, pilihan_orderan
    judul_orderan=judul_entry.get().strip().lower()
    jumlah_orderan=jumlah_buku.get()
    kategori_orderan=kategori_buku.get()
    pilihan_orderan=pilihan_bungkus.get()

    if judul_orderan and jumlah_orderan and kategori_orderan:
        orderan.append({
            "judul": judul_orderan,
            "jumlah": jumlah_orderan,
            "kategori": kategori_orderan,
            "pembungkusan": pilihan_orderan
        })
        judul_entry.delete(0, tk.END)
        jumlah_buku.set("1")
        kategori_buku.set("Anak-anak")
        error_label.configure(text="Pemesanan berhasil!", foreground="green")
    else:
        error_label.configure(text="Isi semua data pemesanan", foreground="red")

def barang_yang_dipesan():

    tampilkan(lihat_data_page)
    for i in tabel_lihat_data.get_children():
        tabel_lihat_data.delete(i)
    if orderan:
        for l in orderan:
            tabel_lihat_data.insert("", tk.END, values=(l["judul"], l["jumlah"], l["kategori"], l["pembungkusan"]))
    else:
        tabel_lihat_data.insert("", tk.END, values=text_tidak_terisi)
            

def cari_barang():
    tampilkan(cari_data_page)
    keyword=cari_entry.get().strip().lower()
    for i in tabel_cari_data.get_children():
        tabel_cari_data.delete(i)
    if not keyword:
        tabel_cari_data.insert("", tk.END, values=text_tidak_terisi)
        return
    hasil=[o for o in orderan if keyword in o["judul"].lower()]
    if hasil:
        for o in hasil:
            tabel_cari_data.insert("", tk.END, values=(o["judul"], o["jumlah"], o["kategori"], o["pembungkusan"]))
    else:
        tabel_cari_data.insert("", tk.END, values=text_tidak_terisi)

def total_harga():
    tampilkan(total_pesanan_page)
    for i in total_pesanan_tabel.get_children():
        total_pesanan_tabel.delete(i)
    if orderan:
        if kategori_orderan=="Anak-anak":
            harga_tiap_buku=49900
        elif kategori_orderan=="Remaja":
            harga_tiap_buku=70000
        elif kategori_orderan=="Dewasa":
            harga_tiap_buku=100000
        else:
            harga_tiap_buku=150000
        if pilihan_orderan=="Kertas kado":
            harga_pembungkusan=8000
        else:
            harga_pembungkusan=0
        total_belanja=harga_tiap_buku * int(jumlah_orderan) + harga_pembungkusan
        total_data=[kategori_orderan, str(jumlah_orderan), f"Rp{harga_tiap_buku:,}" , pilihan_orderan, f"Rp{total_belanja:,}"]
        total_pesanan_tabel.insert("", tk.END, values=total_data)
    else:
        total_pesanan_tabel.insert("", tk.END, values=text_tidak_terisi)


text_tidak_terisi=["Belum ada data","-","-","-"]
total_pesanan_page=ttk.Frame(window)
home_page=ttk.Frame(window)
register_page=ttk.Frame(window)
login_page=ttk.Frame(window)
input_page=ttk.Frame(window)
lihat_data_page=ttk.Frame(window)
cari_data_page=ttk.Frame(window)

styling.configure("Treeview.Heading", background="#0C7C59", foreground="#f4f3ee", font=("Segoe UI", 10, "bold"))
styling.configure("Treeview", background="#D5896F", fieldbackground="#0EAD69")
styling.configure("Custom.TFrame", background="#80a4ed", borderwidth=5, relief="sunken")
styling.configure("TButton", background="#bb4430", pady=5, padx=3, font=("Segoe UI", 10, "bold"))
styling.configure("TFrame", background="#f4f3ee")
styling.configure("TLabel", font=("Segoe UI", 10, "bold"), foreground="#2C3E50", background="#f4f3ee")

#HOME PAGE
welcome_label=ttk.Label(home_page, text="Welcome!", font=("Segoe UI", 35))
welcome_label.pack(pady=40)
createacc_label=ttk.Label(home_page, text="Create account?", font=("Segoe UI", 10))
createacc_label.pack(pady=10)
register_btn=ttk.Button(home_page, text=" Register", command=lambda:tampilkan(register_page))
register_btn.pack()
alreadyhaveacc_label=ttk.Label(home_page, text="Already have an account", font=("Segoe UI", 10))
alreadyhaveacc_label.pack(pady=10)
login_btn=ttk.Button(home_page, text="Login", command=lambda:tampilkan(login_page))
login_btn.pack()
#######################################################################

# REGISTER PAGE
register_label=ttk.Label(register_page, text="Register", font=("Segoe UI", 20, "bold"))
register_label.pack(pady=20)
nama_label=ttk.Label(register_page, text="Nama:")
nama_label.pack()
nama_entry=ttk.Entry(register_page)
nama_entry.pack()
usia_label=ttk.Label(register_page, text="Usia:")
usia_label.pack()
usia_entry=ttk.Entry(register_page)
usia_entry.pack()
jeniskelamin_label=ttk.Label(register_page, text="Jenis kelamin:")
jeniskelamin_label.pack()
jeniskelamin_entry=ttk.Entry(register_page)
jeniskelamin_entry.pack()
usrnm_label=ttk.Label(register_page, text="Username:")
usrnm_label.pack()
usrnm_entry=ttk.Entry(register_page)
usrnm_entry.pack()
pw_label=ttk.Label(register_page, text="Password:")
pw_label.pack()
pw_entry=ttk.Entry(register_page)
pw_entry.pack()
regis_btn=ttk.Button(register_page, text="Submit", command=lambda:submitregister())
regis_btn.pack(pady=5)
regis_error_messages=ttk.Label(register_page, text="")
kembali_btn=ttk.Button(register_page, text="Kembali", command=lambda:tampilkan(home_page))
kembali_btn.pack()
regis_error_messages.pack()
########################################################################

# LOGIN PAGE
hasil_label=ttk.Label(login_page, text="")
hasil_label.pack()
login_label=ttk.Label(login_page, text="Login", font=("Segoe UI", 20, "bold"))
login_label.pack(pady=20)
username_label=ttk.Label(login_page, text="Username:")
username_label.pack()
username_entry=ttk.Entry(login_page)
username_entry.pack()
password_label=ttk.Label(login_page, text="Password:")
password_label.pack()
password_entry=ttk.Entry(login_page, show="*")
password_entry.pack()
login_btn=ttk.Button(login_page, text="Login", command=login)
login_btn.pack(pady=20)
login_error_messages=ttk.Label(login_page, text="")
kembali_btn2=ttk.Button(login_page, text="Kembali", command=lambda:tampilkan(home_page))
kembali_btn2.pack()
login_error_messages.pack()
########################################################################

# INPUT PAGE
pemesanan_label=ttk.Label(input_page, text="Pemesanan Buku", font=("Segoe UI", 20, "bold"))
pemesanan_label.pack(pady=20)
form_pemesanan=ttk.Frame(input_page, style="Custom.TFrame", padding=20)
form_pemesanan.pack(pady=20)
judul_label=ttk.Label(form_pemesanan, text="Judul Buku:").grid(row=1, column=0, padx=10, sticky="w")
judul_entry=ttk.Entry(form_pemesanan, width=20)
judul_entry.grid(row=1, column=1, sticky="w", padx=10)
jumlah_buku_label=ttk.Label(form_pemesanan, text="Jumlah Buku:").grid(row=2, column=0, padx=10, sticky="w")
jumlah_buku=ttk.Spinbox(form_pemesanan, from_=1, to=10, width=10, state="readonly")
jumlah_buku.grid(row=2, column=1, padx=10, sticky="w")
kategori_buku_label=ttk.Label(form_pemesanan, text="Kategori Buku:").grid(row=3, column=0, padx=10, sticky="w")
kategori_buku=ttk.Combobox(form_pemesanan, values=["Anak-anak","Remaja","Dewasa","Segala Umur"], state="readonly", width=37)
kategori_buku.grid(row=3, column=1, sticky="w", padx=10)
pembungkusan_label=ttk.Label(form_pemesanan, text="Pembungkusan:").grid(row=4, column=0, padx=10, sticky="w")
pilihan_bungkus=tk.StringVar()
pilihan_bungkus.set("Polosan")
kertaskado=ttk.Radiobutton(form_pemesanan, text="Kertas kado", variable=pilihan_bungkus, value="Kertas kado")
kertaskado.grid(row=4, column=1, sticky="w", padx=10)
polosan=ttk.Radiobutton(form_pemesanan, text="Polosan",variable= pilihan_bungkus, value="Polosan")
polosan.grid(row=4, column=1, sticky="e", padx=10)
submit_order_btn=ttk.Button(input_page, text="Submit Order", command=order)
submit_order_btn.pack(pady=20)
page_tabel=ttk.Frame(input_page)
page_tabel.pack()
lihat_pesanan_btn=ttk.Button(page_tabel, text="Lihat pesanan", command=barang_yang_dipesan)
lihat_pesanan_btn.grid(row=1, column=0, pady=10)
cari_pesanan_btn=ttk.Button(page_tabel, text="Cari pesanan", command=lambda:tampilkan(cari_data_page))
cari_pesanan_btn.grid(row=1, column=1, pady=10)
total_pesanan_btn=ttk.Button(page_tabel, text="Lihat harga", command=total_harga) 
total_pesanan_btn.grid(row=1, column=2, pady=10)
error_label=ttk.Label(input_page, text="" )
error_label.pack()
########################################################################

#TOTAL PESANAN PAGE
total_pesanan_label=ttk.Label(total_pesanan_page, text="Total Pesanan Buku", font=("Segoe UI", 20, "bold"))
total_pesanan_label.pack(pady=20)
total_pesanan_tombol_kembali=ttk.Button(total_pesanan_page, text="Kembali", command=lambda:tampilkan(input_page))

##########################################################################

kolom=["Judul Buku","Jumlah Buku","Kategori Buku","Pembungkusan"]
mencari_data_label=ttk.Label(cari_data_page, text="Mencari Data Buku yang Dipesan", font=("Segoe UI", 20, "bold"))
mencari_data_label.pack(pady=20)
cari_pesanan_label=ttk.Label(cari_data_page, text="Fitur pencarian", font=("Segoe UI", 12))
cari_pesanan_label.pack(pady=10)
cari_entry=ttk.Entry(cari_data_page, width=30)
cari_entry.pack()
cari_btn=ttk.Button(cari_data_page, text="Cari", command=cari_barang)
cari_btn.pack()
tabel_cari_data=ttk.Treeview(cari_data_page, columns=kolom, show="headings", height=7)
tabel_cari_data.pack(pady=20)
cari_pesanan_kembali=ttk.Button(cari_data_page, text="Kembali", command=lambda:tampilkan(input_page))
cari_pesanan_kembali.pack()

for i in kolom:
    tabel_cari_data.heading(i, text=i)

melihat_data_label=ttk.Label(lihat_data_page, text="Melihat Buku yang Dipesan", font=("Segoe UI",20, "bold"))
melihat_data_label.pack(pady=20)
tabel_lihat_data=ttk.Treeview(lihat_data_page, columns=kolom, show="headings", height=7)
tabel_lihat_data.pack(pady=20)
lihat_data_kembali=ttk.Button(lihat_data_page, text="Kembali", command=lambda:tampilkan(input_page))
lihat_data_kembali.pack()
for u in kolom:
    tabel_lihat_data.heading(u, text=u)

kolom_checkout=["Kategori Buku", "Jumlah Buku", "Harga per Buku", "Pembungkusan", "Total Harga"]
total_pesanan_tabel=ttk.Treeview(total_pesanan_page, column=kolom_checkout, show="headings", height=7)
for p in kolom_checkout:
    total_pesanan_tabel.heading(p, text=p)
total_pesanan_tabel.pack()
catatan_total_pesanan=ttk.Frame(total_pesanan_page)
catatan_total_pesanan.pack(pady=20)
harga_bukuanak_label=ttk.Label(catatan_total_pesanan, text="Harga buku anak-anak: Rp49,900")
harga_bukuanak_label.grid(row=0, column=0)
harga_bukuremaja_label=ttk.Label(catatan_total_pesanan, text="Harga buku remaja: Rp70,000")
harga_bukuremaja_label.grid(row=0, column=1)
harga_bukudewasa_label=ttk.Label(catatan_total_pesanan, text="Harga buku dewasa: Rp100,000")
harga_bukudewasa_label.grid(row=1, column=0)
harga_bukusegalaumur_label=ttk.Label(catatan_total_pesanan, text="Harga buku segala umur: Rp150,000")
harga_bukusegalaumur_label.grid(row=1, column=1)
harga_pembungkusan_label=ttk.Label(catatan_total_pesanan, text="Harga pembungkusan kertas kado: Rp8,000")
harga_pembungkusan_label.grid(row=2, column=0, pady=5, columnspan=2)
total_pesanan_tombol_kembali.pack()

for page in (register_page, home_page, login_page, input_page, lihat_data_page, cari_data_page, total_pesanan_page):
    page.place(x=0, y = 0, relheight=1, relwidth=1)

home_page.tkraise()
window.mainloop()