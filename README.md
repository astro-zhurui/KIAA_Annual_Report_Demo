** A Demo of Annual Report for Astro-PKU**

@ author: Rui Zhu  
@ create time: 2023-12-14
@ update time: 2026-03-06

How to use this demo:
1. 将demo.tex改名，例如：<annual_report_2023>.tex
2. 修改tex文件里的信息，然后编译，会生成同名的pdf文件
注意：如果发现目录并没有另起一页，可以修改<aastex631.cls>文件中997行的\vskip2000pt的数值进行控制
3. 打开<cover/cover_template.pages>文件，编辑封面内容，然后导出成文件<cover_template.pdf>
4. 运行<cover.tex>文件，目的是将<cover_template.pdf>调整成文章pdf相同规格的PDF文件<cover.pdf>
5. 运行<add_cover.py>, 目的是合并文章<annual_report_2023.pdf>和<cover.pdf>，并输出最终pdf文件