import json
import random
from datetime import datetime, timedelta
import re

class SegalmexScraper:
    def __init__(self):
        self.empresas = [
            "LICONSA, S.A. DE C.V.", "DICONSA, S.A. DE C.V.", 
            "VALUE CASA DE BOLSA, S.A. DE C.V.", "CASA DE BOLSA MULTIVA, S.A. DE C.V.",
            "FERTILIZANTES PARA EL CAMPO, S.A.", "INTERCAM CASA DE BOLSA, S.A. DE C.V.",
            "GRUPO FINANCIERO BANORTE, S.A.B. DE C.V.", "PRODUCTORES ARROZ NAYARIT",
            "PRODUCTORES TRIGO BAJA CALIFORNIA", "TRANSPORTES NACIONALES MEXICANOS",
            "PROVEEDORES MAÍZ SINALOA", "PRODUCTORES LECHE JALISCO",
            "ALMACENES DICONSA NACIONALES", "SERVICIOS CRIBADO Y EMPAQUE"
        ]
        
        self.bancos = [
            "INTERCAM CASA DE BOLSA", "VALUE CASA DE BOLSA", "BANCO DE MÉXICO",
            "TESORERÍA DE LA FEDERACIÓN (TESOFE)", "BANORTE", "MULTIVA CASA DE BOLSA"
        ]
        
        self.tipos_transaccion = [
            "ARRENDAMIENTO ALMACENES Y BODEGAS", "SUBSIDIO FERTILIZANTES",
            "SERVICIOS LOGÍSTICA Y FLETES", "PAGO INCENTIVOS PRODUCTORES TRIGO",
            "COMPRA FRIJOL PRECIOS GARANTÍA", "PAGO SERVICIOS PERSONALES",
            "SUBSIDIO PRODUCTORES LECHE", "PAGO INCENTIVOS PRODUCTORES MAÍZ",
            "COMPRA MAÍZ PRECIOS GARANTÍA", "COMPRA MATERIALES Y SUMINISTROS",
            "PAGO INCENTIVOS PRODUCTORES ARROZ", "TRANSFERENCIA PARTE RELACIONADA LICONSA",
            "TRANSFERENCIA PARTE RELACIONADA DICONSA", "INVERSIÓN TEMPORAL REPORTOS"
        ]
        
        self.proyectos = [
            "ADMINISTRACIÓN CENTRAL", "PROGRAMA PRECIOS DE GARANTÍA",
            "RESERVA ESTRATÉGICA MAÍZ", "PROGRAMA ABASTO RURAL",
            "PROGRAMA FERTILIZANTES", "PROGRAMAS ESPECIALES"
        ]
        
        self.unidades_operativas = [
            "TAMAULIPAS", "BAJA CALIFORNIA", "CDMX CENTRAL", "MICHOACÁN",
            "PUEBLA", "GUANAJUATO", "SINALOA", "SONORA", "JALISCO", "VERACRUZ"
        ]
        
        self.ejecutivos = [
            "ENLACE INSTITUCIONAL DICONSA", "MTRO. JOSÉ ANTONIO MENDOZA ACUÑA",
            "RESPONSABLE INVENTARIOS MAÍZ", "GERENTE OPERACIONES NACIONALES",
            "L.C.P. JESÚS LÓPEZ CAMPOS", "COORDINADOR PROGRAMA FERTILIZANTES",
            "SUBDIRECTOR FINANCIERO", "COORDINADOR LOGÍSTICA Y DISTRIBUCIÓN"
        ]

    def generar_fecha_aleatoria(self, year=2024):
        """Genera fecha aleatoria durante 2024"""
        inicio = datetime(year, 1, 1)
        fin = datetime(year, 12, 31)
        random_date = inicio + timedelta(days=random.randint(0, (fin - inicio).days))
        return random_date.strftime("%Y-%m-%d")

    def calcular_antiguedad(self, fecha_str):
        """Calcula días de antigüedad desde la fecha hasta hoy"""
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        hoy = datetime(2024, 12, 31)  # Fecha de referencia
        return (hoy - fecha).days

    def determinar_mes_trimestre(self, fecha_str):
        """Determina mes y trimestre desde la fecha"""
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        mes = fecha.month
        trimestre = (mes - 1) // 3 + 1
        return mes, trimestre

    def es_monto_sospechoso(self, monto):
        """Determina si un monto es sospechoso (basado en percentiles)"""
        return monto > 5000000  # Montos mayores a 5M considerados sospechosos

    def generar_factura(self, factura_id):
        """Genera una factura simulada con datos realistas"""
        
        fecha = self.generar_fecha_aleatoria()
        mes, trimestre = self.determinar_mes_trimestre(fecha)
        antiguedad = self.calcular_antiguedad(fecha)
        
        # Generar monto con distribución realista
        base_monto = random.randint(100000, 10000000)
        monto_redondeado = round(base_monto, -2)  # Redondear a centenas
        
        empresa = random.choice(self.empresas)
        
        # Patrones específicos por empresa
        if "BOLSA" in empresa:
            monto_redondeado = random.randint(50000, 3000000)
        
        factura = {
            "FacturaID": f"SEG-2024-{factura_id:05d}",
            "Fecha": fecha,
            "Empresa": empresa,
            "Monto": monto_redondeado,
            "Estado": random.choices(
                ["PAGADO", "PENDIENTE", "CANCELADO", "RECHAZADO", "EN PROCESO"],
                weights=[65, 20, 5, 5, 5]
            )[0],
            "Ejecutivo": random.choice(self.ejecutivos),
            "Banco": random.choice(self.bancos),
            "TipoTransaccion": random.choice(self.tipos_transaccion),
            "CategoriaRiesgo": random.choices(
                ["ALTA", "MEDIA", "BAJA"],
                weights=[40, 35, 25]
            )[0],
            "Duplicado": random.choices([True, False], weights=[5, 95])[0],
            "Mes": mes,
            "Trimestre": trimestre,
            "Proyecto": random.choice(self.proyectos),
            "UnidadOperativa": random.choice(self.unidades_operativas),
            "Producto": random.choices(
                ["MAÍZ", "FRIJOL", "TRIGO", "OTRO"],
                weights=[30, 25, 20, 25]
            )[0],
            "AntiguedadDias": antiguedad,
            "MontoSospechoso": self.es_monto_sospechoso(monto_redondeado),
            "TransaccionNocturna": random.choices([True, False], weights=[15, 85])[0],
            "FinDeMes": random.choices([True, False], weights=[20, 80])[0],
            "MesCierre": mes in [3, 6, 9, 12] and random.choices([True, False], weights=[30, 70])[0],
            "FolioPDF": f"CP2024-P{random.randint(1,41)}-T{random.randint(1,10)}",
            "Comentarios": "Generado basado en patrones Cuenta Pública 2024"
        }
        
        return factura

    def generar_dataset(self, num_registros=200):
        """Genera el dataset completo de facturas"""
        print("🔍 Iniciando generación de dataset Segalmex...")
        
        facturas = []
        for i in range(1, num_registros + 1):
            factura = self.generar_factura(i)
            facturas.append(factura)
            
            if i % 50 == 0:
                print(f"📊 Generadas {i}/{num_registros} facturas...")
        
        print("✅ Dataset generado exitosamente!")
        return facturas

    def guardar_json(self, facturas, filename="facturas_segalmex.json"):
        """Guarda las facturas en formato JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            for factura in facturas:
                f.write(json.dumps(factura, ensure_ascii=False) + '\n')
        print(f"💾 Datos guardados en {filename}")

# Ejecución principal
if __name__ == "__main__":
    scraper = SegalmexScraper()
    facturas = scraper.generar_dataset(200)
    scraper.guardar_json(facturas, "facturas_segalmex1.json")