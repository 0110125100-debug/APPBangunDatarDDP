import streamlit as st


st.title('Aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi', 'luas segitiga', 'luas lingkaran', 'luas persegi panjang'])

if menu == 'luas persegi' : 
    st.write(':blue[ini halaman untuk menghitung luas persegi]')
    st.markdown(':blue[luas persegi panjang]')
    st.image('https://i.pinimg.com/originals/3d/00/12/3d0012971d664495d9a6068bc26feeee.png', caption='gambar persegi')
    sisi = st.number_input('silahkan masukan sisi', min_value=0)
    if st.button('hitung') : 
     luas = sisi * sisi
     st.write(f'luas persegi adalah {luas}')


if menu == 'luas segitiga' : 
    st.write(':blue[ini halaman untuk menghitung luas segitiga]')
    st.markdown(':blue[luas segitiga]')
    st.image('https://tse4.mm.bing.net/th/id/OIP.D1Mc7ZQbmyBTmfY84M5-YwHaEK?w=333&h=187&c=7&r=0&o=7&cb=ucfimg2&dpr=1.5&pid=1.7&rm=3&ucfimg=1', caption='gambar luas segitiga')
    alas = st.number_input('masukan alas segitiga', min_value=0)
    tinggi = st.number_input('masukan tinggi segitiga', min_value=0)
    if st.button('hitung luas segitiga') :
        luas = 0.5 * alas * tinggi
        st.write(f'luas segitiga adalah {luas}')


if menu == 'luas lingkaran' : 
   st.write(':blue[ini halaman untuk menghitung luas lingkaran]')
   st.markdown(':blue[luas lingkaran]')
   st.image('https://pulpent.com/wp-content/uploads/2022/03/Rumus-Luas-Lingkaran.png', caption='gambar lingkaran')
   phi = 3.14
   jari_jari= st.number_input('masukan jari jari lingkaran', min_value=0)
   if st.button('hitung luas lingkaran') :
      luas = phi * jari_jari * jari_jari
      st.write(f'luas lingkaran adalah {luas}')
      def luas_lingkaran(jari_jari):
         phi = 3.14
         return phi * jari_jari * jari_jari

if menu == 'luas persegi panjang' :
   st.write(':blue[ini halaman untuk menghitung luas persegi panjang]')
   st.markdown(':blue[luas persegi panjang]')
   st.image('https://cilacapklik.com/wp-content/uploads/2022/06/Rumus-Persegi-Panjang-768x432.png', caption='gambar persegi panjang')
   panjang = st.number_input('masukan panjang persegi panjang', min_value=0)
   lebar = st.number_input('masukan lebar persegi panjang', min_value=0)
   if st.button('hitung luas persegi panjang') : 
      luas = panjang * lebar
      st.write(f'luas persegi panjang adalah {luas}')
      def luas_persegi_panjang(panjang, lebar):
       return panjang * lebar
     

