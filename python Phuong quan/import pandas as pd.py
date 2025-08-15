import pandas as pd

# File gốc
file_path = 'TinhThanhVietNam2025.xlsx'
sheet_name = '3321-2025'

# Đọc dữ liệu
df = pd.read_excel(file_path, sheet_name=sheet_name)
df.columns = df.columns.str.strip()

# --- Hà Nội ---
# Lọc phường Hà Nội và xử lý dân số
df_hn = df[
    (df['Tỉnh / Thành Phố'] == 'Thành phố Hà Nội') &
    (df['Cấp'].str.strip() == 'Phường')
].copy()
df_hn['POPULATION'] = pd.to_numeric(df_hn['POPULATION'], errors='coerce')
df_hn = df_hn[df_hn['POPULATION'].notna()]

# Lấy top 50 dân số cao nhất, rồi random 10
top_hn = df_hn.nlargest(50, 'POPULATION')
sample_hn = top_hn.sample(n=10, random_state=42)
sample_hn = sample_hn[['Tỉnh / Thành Phố', 'Tên']]
sample_hn.columns = ['city', 'ward']

# --- Cà Mau ---
df_cm = df[
    (df['Tỉnh / Thành Phố'] == 'Tỉnh Cà Mau') &
    (df['Cấp'].str.strip().isin(['Phường', 'Xã']))
].copy()

# Random 5 xã/phường của Cà Mau
sample_cm = df_cm.sample(n=5, random_state=24)
sample_cm = sample_cm[['Tỉnh / Thành Phố', 'Tên']]
sample_cm.columns = ['city', 'ward']

# --- Gộp kết quả ---
combined_df = pd.concat([sample_hn, sample_cm], ignore_index=True)

# --- Xuất Excel ---
output_file = '15_phuong_xa_HN_CaMau.xlsx'
combined_df.to_excel(output_file, index=False)

print(f"✅ Đã xuất 15 phường/xã ra file: {output_file}")
