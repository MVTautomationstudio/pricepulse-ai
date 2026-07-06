import pandas as pd
class ExcelExporter:
    def export(self,records,out): pd.DataFrame(records).to_excel(out,index=False)
