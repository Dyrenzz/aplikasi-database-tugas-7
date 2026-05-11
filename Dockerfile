# 1. Gunakan base image resmi SQL Server 2022 dari Microsoft
FROM mcr.microsoft.com/mssql/server:2022-latest

# 2. Atur user ke root sementara (opsional, berguna jika ingin setting folder)
USER root

# 3. Buat direktori untuk script atau backup di dalam container jika nanti dibutuhkan
RUN mkdir -p /var/opt/mssql && chown -R mssql /var/opt/mssql

# 4. Kembalikan user ke 'mssql' untuk alasan keamanan (Best Practice)
USER mssql

# 5. Ekspos port default SQL Server
EXPOSE 1433