#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# v31精细展示优化：账户重置按钮按状态显示清空表单/取消编辑；优化工时表列宽与输入宽度。
# 使用：关闭旧服务，在本脚本所在目录运行（数据保存在同目录的data文件夹）。
# data/team_access.sqlite保存账户及日志，业务备份不含该文件；完整迁移请备份整个data目录。
"""掌柜点卯簿：来源明细/全行表/个人饼图/通知修订版（Python3.10+）。
双击运行（需关联.py），自动打开网页；升级前关闭旧服务。

首次启动会自动创建超级用户admin，并在控制台显示仅出现一次的随机初始密码；
登录后请立即修改。也可在首次启动前通过环境变量TEAM_ADMIN_USERNAME和
TEAM_ADMIN_PASSWORD（10～256个字符）指定初始管理员和初始密码。
分配明细按当前员工和当前选中来源记录日过滤，仅正数分配，跨全部目标日期。
同日多条来源保留手工编号区分；分配提交仍仅作用当前来源，守恒不变。
所有数据表取消内部纵向高度限制，全部员工/记录随页面自然展开，宽日期表仍横向滚动。
人员选择弹层、提示消息及模态外层仍保留必要滚动，不再在数据表内上下滚。
取消柱形图，每位选定员工一个饼图：非三薪工时、等效天或每日主状态天数。
值班细分周六日与非周六日；小时按计入属性拆分，天数按主状态一日一次。
休/未排0小时不占工时饼图；天数模式可查看，非任职日和原三薪日不纳入。
图表为只读派生数据，原统计值及CSV列保持不变。
提示区在标题右上独立预留，默认最新一条，不覆盖工作表；全文可悬停或看固定提示行。
原业务规则、R01-R10、空白数据库、七项初始属性及默认起始2026-12-16保持不变。
"""
THIRD_PARTY_LICENSES = '\n                                 Apache License\n                           Version 2.0, January 2004\n                        http://www.apache.org/licenses/\n\n   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\n\n   1. Definitions.\n\n      "License" shall mean the terms and conditions for use, reproduction,\n      and distribution as defined by Sections 1 through 9 of this document.\n\n      "Licensor" shall mean the copyright owner or entity authorized by\n      the copyright owner that is granting the License.\n\n      "Legal Entity" shall mean the union of the acting entity and all\n      other entities that control, are controlled by, or are under common\n      control with that entity. For the purposes of this definition,\n      "control" means (i) the power, direct or indirect, to cause the\n      direction or management of such entity, whether by contract or\n      otherwise, or (ii) ownership of fifty percent (50%) or more of the\n      outstanding shares, or (iii) beneficial ownership of such entity.\n\n      "You" (or "Your") shall mean an individual or Legal Entity\n      exercising permissions granted by this License.\n\n      "Source" form shall mean the preferred form for making modifications,\n      including but not limited to software source code, documentation\n      source, and configuration files.\n\n      "Object" form shall mean any form resulting from mechanical\n      transformation or translation of a Source form, including but\n      not limited to compiled object code, generated documentation,\n      and conversions to other media types.\n\n      "Work" shall mean the work of authorship, whether in Source or\n      Object form, made available under the License, as indicated by a\n      copyright notice that is included in or attached to the work\n      (an example is provided in the Appendix below).\n\n      "Derivative Works" shall mean any work, whether in Source or Object\n      form, that is based on (or derived from) the Work and for which the\n      editorial revisions, annotations, elaborations, or other modifications\n      represent, as a whole, an original work of authorship. For the purposes\n      of this License, Derivative Works shall not include works that remain\n      separable from, or merely link (or bind by name) to the interfaces of,\n      the Work and Derivative Works thereof.\n\n      "Contribution" shall mean any work of authorship, including\n      the original version of the Work and any modifications or additions\n      to that Work or Derivative Works thereof, that is intentionally\n      submitted to Licensor for inclusion in the Work by the copyright owner\n      or by an individual or Legal Entity authorized to submit on behalf of\n      the copyright owner. For the purposes of this definition, "submitted"\n      means any form of electronic, verbal, or written communication sent\n      to the Licensor or its representatives, including but not limited to\n      communication on electronic mailing lists, source code control systems,\n      and issue tracking systems that are managed by, or on behalf of, the\n      Licensor for the purpose of discussing and improving the Work, but\n      excluding communication that is conspicuously marked or otherwise\n      designated in writing by the copyright owner as "Not a Contribution."\n\n      "Contributor" shall mean Licensor and any individual or Legal Entity\n      on behalf of whom a Contribution has been received by Licensor and\n      subsequently incorporated within the Work.\n\n   2. Grant of Copyright License. Subject to the terms and conditions of\n      this License, each Contributor hereby grants to You a perpetual,\n      worldwide, non-exclusive, no-charge, royalty-free, irrevocable\n      copyright license to reproduce, prepare Derivative Works of,\n      publicly display, publicly perform, sublicense, and distribute the\n      Work and such Derivative Works in Source or Object form.\n\n   3. Grant of Patent License. Subject to the terms and conditions of\n      this License, each Contributor hereby grants to You a perpetual,\n      worldwide, non-exclusive, no-charge, royalty-free, irrevocable\n      (except as stated in this section) patent license to make, have made,\n      use, offer to sell, sell, import, and otherwise transfer the Work,\n      where such license applies only to those patent claims licensable\n      by such Contributor that are necessarily infringed by their\n      Contribution(s) alone or by combination of their Contribution(s)\n      with the Work to which such Contribution(s) was submitted. If You\n      institute patent litigation against any entity (including a\n      cross-claim or counterclaim in a lawsuit) alleging that the Work\n      or a Contribution incorporated within the Work constitutes direct\n      or contributory patent infringement, then any patent licenses\n      granted to You under this License for that Work shall terminate\n      as of the date such litigation is filed.\n\n   4. Redistribution. You may reproduce and distribute copies of the\n      Work or Derivative Works thereof in any medium, with or without\n      modifications, and in Source or Object form, provided that You\n      meet the following conditions:\n\n      (a) You must give any other recipients of the Work or\n          Derivative Works a copy of this License; and\n\n      (b) You must cause any modified files to carry prominent notices\n          stating that You changed the files; and\n\n      (c) You must retain, in the Source form of any Derivative Works\n          that You distribute, all copyright, patent, trademark, and\n          attribution notices from the Source form of the Work,\n          excluding those notices that do not pertain to any part of\n          the Derivative Works; and\n\n      (d) If the Work includes a "NOTICE" text file as part of its\n          distribution, then any Derivative Works that You distribute must\n          include a readable copy of the attribution notices contained\n          within such NOTICE file, excluding those notices that do not\n          pertain to any part of the Derivative Works, in at least one\n          of the following places: within a NOTICE text file distributed\n          as part of the Derivative Works; within the Source form or\n          documentation, if provided along with the Derivative Works; or,\n          within a display generated by the Derivative Works, if and\n          wherever such third-party notices normally appear. The contents\n          of the NOTICE file are for informational purposes only and\n          do not modify the License. You may add Your own attribution\n          notices within Derivative Works that You distribute, alongside\n          or as an addendum to the NOTICE text from the Work, provided\n          that such additional attribution notices cannot be construed\n          as modifying the License.\n\n      You may add Your own copyright statement to Your modifications and\n      may provide additional or different license terms and conditions\n      for use, reproduction, or distribution of Your modifications, or\n      for any such Derivative Works as a whole, provided Your use,\n      reproduction, and distribution of the Work otherwise complies with\n      the conditions stated in this License.\n\n   5. Submission of Contributions. Unless You explicitly state otherwise,\n      any Contribution intentionally submitted for inclusion in the Work\n      by You to the Licensor shall be under the terms and conditions of\n      this License, without any additional terms or conditions.\n      Notwithstanding the above, nothing herein shall supersede or modify\n      the terms of any separate license agreement you may have executed\n      with Licensor regarding such Contributions.\n\n   6. Trademarks. This License does not grant permission to use the trade\n      names, trademarks, service marks, or product names of the Licensor,\n      except as required for reasonable and customary use in describing the\n      origin of the Work and reproducing the content of the NOTICE file.\n\n   7. Disclaimer of Warranty. Unless required by applicable law or\n      agreed to in writing, Licensor provides the Work (and each\n      Contributor provides its Contributions) on an "AS IS" BASIS,\n      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or\n      implied, including, without limitation, any warranties or conditions\n      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A\n      PARTICULAR PURPOSE. You are solely responsible for determining the\n      appropriateness of using or redistributing the Work and assume any\n      risks associated with Your exercise of permissions under this License.\n\n   8. Limitation of Liability. In no event and under no legal theory,\n      whether in tort (including negligence), contract, or otherwise,\n      unless required by applicable law (such as deliberate and grossly\n      negligent acts) or agreed to in writing, shall any Contributor be\n      liable to You for damages, including any direct, indirect, special,\n      incidental, or consequential damages of any character arising as a\n      result of this License or out of the use or inability to use the\n      Work (including but not limited to damages for loss of goodwill,\n      work stoppage, computer failure or malfunction, or any and all\n      other commercial damages or losses), even if such Contributor\n      has been advised of the possibility of such damages.\n\n   9. Accepting Warranty or Additional Liability. While redistributing\n      the Work or Derivative Works thereof, You may choose to offer,\n      and charge a fee for, acceptance of support, warranty, indemnity,\n      or other liability obligations and/or rights consistent with this\n      License. However, in accepting such obligations, You may act only\n      on Your own behalf and on Your sole responsibility, not on behalf\n      of any other Contributor, and only if You agree to indemnify,\n      defend, and hold each Contributor harmless for any liability\n      incurred by, or claims asserted against, such Contributor by reason\n      of your accepting any such warranty or additional liability.\n\n   END OF TERMS AND CONDITIONS\n\n   APPENDIX: How to apply the Apache License to your work.\n\n      To apply the Apache License to your work, attach the following\n      boilerplate notice, with the fields enclosed by brackets "[]"\n      replaced with your own identifying information. (Don\'t include\n      the brackets!)  The text should be enclosed in the appropriate\n      comment syntax for the file format. We also recommend that a\n      file or class name and description of purpose be included on the\n      same "printed page" as the copyright notice for easier\n      identification within third-party archives.\n\n   Copyright [yyyy] [name of copyright owner]\n\n   Licensed under the Apache License, Version 2.0 (the "License");\n   you may not use this file except in compliance with the License.\n   You may obtain a copy of the License at\n\n       http://www.apache.org/licenses/LICENSE-2.0\n\n   Unless required by applicable law or agreed to in writing, software\n   distributed under the License is distributed on an "AS IS" BASIS,\n   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.\n   See the License for the specific language governing permissions and\n   limitations under the License.\n\n\n\n\n\n========================================================================\nApache ECharts Subcomponents:\n\nThe Apache ECharts project contains subcomponents with separate copyright\nnotices and license terms. Your use of the source code for these\nsubcomponents is also subject to the terms and conditions of the following\nlicenses.\n\nBSD 3-Clause (d3.js):\nThe following files embed [d3.js](https://github.com/d3/d3) BSD 3-Clause:\n    `/src/chart/treemap/treemapLayout.ts`,\n    `/src/chart/tree/layoutHelper.ts`,\n    `/src/chart/graph/forceHelper.ts`,\n    `/src/util/number.ts`\nSee `/licenses/LICENSE-d3` for details of the license.\n\n\nApache ECharts\nCopyright 2017-2023 The Apache Software Foundation\n\nThis product includes software developed at\nThe Apache Software Foundation (https://www.apache.org/).\n'
import base64,zlib
_HTML_COMPRESSED_B64=(
    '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'
    '0WKE/f1uThV1LHE8b8jLhjRjvpw8weaBHto3T5xKPaRun2LpZ2haG7Zfi9E9mTbfu4eTewP/72lFNnpPIEDdaOisWjW+lzAugjR6oxS94ecQ7Wu5EMDmG+Yv'
    '2jgNmZKzqt3Y4OMGZ9nGqcbn2lltUL93YIMYdbXTsAWemXIHBR8vqaUYFrmzcWuxQfIUAuH5BmgZk+QKjvLFakNfEAFvO1H10Is27q2BiyjNjOoL1XssyoyO'
    'Co7OrvZr5oh084wzT7bi43wwYCdj8WCPBvvSbG6ySXMLk/HeYJBkNd8YTnn9mbc3ZP4uMEV8tGGOwd84NegGV9gD1DZHOuwpG2H7FzZTEI4bonS9Yv6nwg5e'
    'lZrmQmsqnmyYqu9ssPJQK8ShfrVyqP/8p7/68vd+HVvwz3/2m+bhp7+hD9/86Ef20++YkF/7iY3zd23I/2lC/vz3Tchv/W334DLns+YfH+x7+vm8/rytP+/o'
    'z7v6857+fF9/3tefH+jP3q75NfnsndciwnP+5Q9//PL3fvzyd/81vuszauWff/abQfhvuGe0PYjzOz78135Sc+hr7pqv5qh5aS6aXlKuPfS/+bU/+sWv/kZw'
    '7n/z27/FgFcd/d/++N988//8S8R8+Y/+TXD4f/N7vy7ZmWP/5R/98Tf/5J/aWOa8//Zn/z4I1KP+5//p91/+5t+2Yeacf/nTX/vFv/hXJrDujH/5z/7dy9/6'
    'k7/+P/7+Nz/6K3faxYFo4J/94nd/wodf/48v//m/O+Ok/+Y3f/bNj3/87V/+m5e/81f2xA/D/vo//fCbf/zjs07+b379H7z8rX/585/+7OU//OG3P/tPUgE5'
    'O/2HH//pt//wP8gHc+y7T9/8wd//5rf/wBEAPvzP/+wX//PP6mgBW6FaUgA9+s1Pfsj0P/qrb3/jH7ju+ea3/+wXv/Mn3/z2/x59PYsQ+MW//kvfkqAB2uag'
    'qY4IePnP/rdv/86fS1iJAnj5H3788i//OPhuTv9f/Og//vVf/ZWE6Nn/8g/+qXuT81knnA12JMC3f/Kn3/yv/0jCIiLgQ1up8Nmd/d/+3Z988w9/JGHy/s3v'
    '/Tt58ec/ev2v//A3v/n9f/LyD/6Ba+2ck1ezMmc+Zte3f/YX2npz1L/8w3/6zY9/JkH2lH/5l7/98p//rqbTI/7nf/HHf/2Hf/Ttj36oxUYn/V//6R+ypT/+'
    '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'
    '3DCz5xRmh9RLZXV7fW32/wPj+81t'
)
_SEED_COMPRESSED_B64=(
    'eNrt3H9s49ZhwHFRsin/5v3mOT7HchzHZs6uTz74vFsRdM5FuRq5XBPHt+aQbQJPendWTxYdkXLqAmnANFmGLMCGAcs1Rf7YhiYI'
    'OmTDsuGaLgsydH902PbHtv9WFFuHxelhHbBgGAIMHYaRfBJF2pKSAMWWqN8PLtZ7j6Te4/slUo/KIw9fKDkic9WqbppO5nTiQEJR'
    'Er+QySQSiVHvv4VEkx/vicSVxIcbTXwmf7zX31n7iR+f034y8oPhV0YWhyeHt4eKQ/85+AdDZweNwScHqgMf9P/RwGf7f77vnb6D'
    'fb+a/nz6++pfpHV1Qf213l/s/aDnmd6p1L+m7k79YfL5pKb8pnJeOZ/45Dg/q+qPLSmJUqUovmw/XvbqNG/WHCuI58XmVtna2RQV'
    'J1+qOKK6bZbtfLZVqvHkXWn93LTiTgRH1iqlx2siXxbmtshfq5rervIoISJp9sy5tdzKei5z6eLqw5dymdWL9+UezXQ4NmNVMtHj'
    'ZxsbjJ3ptL4ypbhj+7O/YtpiT+5+kn3Xh2YeO7KZd3B0M2t3/M60PjOjuDuOeaVcz8GsFjZK2/HIdD3D9ZV7L+QysU2zpaJXgPXc'
    '+dxa5qG11QdX1i5nHshdnrvunU5mPffo+lxYjPpucwXLq/uKI7dWhWl75QvCBS/iiGLelNsMN3mHLN+5oHxmwamZ5bztmE7NjkWm'
    'YuWLbZrdl33R3JHZyR1kOFL08Ah/T8M4O6XqD86062exvPLZWPROV59M6/PzimsG5d8S1ZJVzFvbolotFYW9N35H7Cz2bp2tJ7Sp'
    '7yeEuO6VN9w/PF3HrF4TTjPdy+OC4Z6YSOsTE8rTaVmzW1tVyx8MYSATr9FGcofadCzHLAfvPlcwt2Qg1rhW5Wqputls3g51ns2o'
    'em6ibZ03SuPVdyM46Y6Pp/Vpbxg/GenLcqxFw7e36Mn1EdmmYtufsblp1bxuHJxpxfKm9CC1LK6ZhZ38dSH3qg9SY/l2VX9gut0p'
    'RQuSz0ZjE18cU/0xYAWnVfROzB8h/uiyY5ETsROLbZqtmJuycNETM86e6NSxY++Qz8ai42ujqj4+rshpwxaOU6pcsxuvt8VK0kid'
    'DSskWrle09Vk0YyF21T93Hi74jTeJp9thMZcTU/rU97MKSItHsxwkeDxFu0dnwXDdvW66lXZhNaWqHhZyJaV87jX6LaMt+y1/rGG'
    'sXRc1VenOrdxkHmjiYPIqH1U9lwjOI8Nq1zyB/JW2axEw8diZxLd0mFQth9iy8c69cfo2+ez0Zi+c0TW+lk5c5TLVsF0SlbFjgSP'
    'xmeP5oZ2g2zTrPjzZnNr8xQ2rFpVVr1RO5zWR0cVNxdkLY+Rf4/EMpRpH39AN7OKzlyGmz4oT/lS9GPI7xGR4KFWH0H+hg6tU6w5'
    'O2ER78vdv3LpwnrmVIdGWzrUqYNFMg0/ifzIYVfRgtnefVgO2MKGKNa81zBwID5kG8kf8bMzUm0dpvQDnab0MEtvfDeCB9eGI7NM'
    'vQ/ajdeRVsPBnm0UMNbiZfOKKNdnmZFOs0zjbcIub2tu32Ba13XFlRNwMP8Ff4ZiBegw0XqffN7HhB3W4RNW9XoYkfNAcLEUzkMF'
    'x7uu2tcvsoYxpOr36O3KXp+og5dhd7hfDpWa7LIVf0DIvwPxjhqk7W/oHWFWw0jH+bA5bbZsfP+NDOPkgKp/brRtxw0K4fXZ4HXw'
    'kbSqj40pT8miy8vM+ktfvPD1S1B7QwinVb03rzON+T5VXxlrWwL5Tl4RZKDfHehN+4VwrwelqIqCVS3a9Rc1Vop6YofB0rwWbn7e'
    'zdneqCmIztN0cKRhzKudyl7PP5+tB9I7KVn01chVZ/1i0+5pcY3ZdlZujpv6VYw/7Kv1qzfROCd5gSln6PmeTiWtZ5fP1gO97rIi'
    'L0PvCYraOHU7DCRjxQ2T2xW4Of7q5c1E5qlwJM3svvzaLfeFmbnMl7yCieKerYunFs/MZxfns2e8PcriqnftXNmzy4yRTXaazsKC'
    'Nm45vWBK3rbefWzYfzmQAAAAAAAAXWyA+38AAAAAALqev/6vaH+X8P4BAAAAAIBPi3lFTSxMTib9Hw5kF7NnvuoFlk+dzi41f0ng'
    'p8yfOj2fXUoG6/+K9uOE9w8AAAAAAHz6HUkt9O/7VoDf/wMAAAAA0P34/T8AAAAAAN2P9X8AAAAAALof6/8AAAAAAHQ/1v8BAAAA'
    'AOh+rP8DAAAAAND9/PX/tPa1hPZv2j9qf6u9o/2+9g0vCgAAAAAAfrqOptWT/X39/bvP3nz3rRd333z11ovf2nWf01R1wk++9fQb'
    'u8+84yUc6lWn+72UW7/7yu7bv7377Vfeu3FT65E7ebF3/+yb3k5DKXXUT/jRjWf9WFLGdr/zJ/4bKPINdl9+bfeNG/INBoL7/5cS'
    '2kva+9rfaLva97XXtbdoFAAAAAAA/k8cTp1U9nwjkB5OTSjh1wHqgdS0Ev0uoNffHH4R0DOQGlXktwApPyi/AkhqqenY/T+//wcA'
    'AAAAoPvx+38AAAAAALof6/8AAAAAAHQ/1v8BAAAAAOh+rP8DAAAAAND9WP8HAAAAAKD7sf4PAAAAAAD3/wAAAAAAgPt/AAAAAADw'
    'ycfv/wEAAAAA6H6s/wMAAAAA0P1Y/wcAAAAAoPv56/9prZjQPtB+rP299qb2nPZ7XhQAAAAAAHxMk8dTCzNXanapImw775Q2xVes'
    'ilixS+bCIxtm5dqGWRrVUmeHw12KpiPy1raoVktFcURPzWtlYW6LvLf5Wlnkt7Ons8d7Ukua6TjV0pWat3PBdMyydS2/vZjVU6nJ'
    'Sdsxq07wPounFs/MZxfns2f6kyldK5ql8s7P9SmpwwcL5lb21EBw/+8mtO9pNzRX+y/t37U3tB/SZgAAAAAA/FQdTS0o+74bOH5b'
    '6qzS+usA7UhqXtn7dYB+PLWktPo2oGckNak0vwxI9ad0JfgKIKmmDvcXzC1//b9Xu5nQ3td+qP2V9udeEAAAAAAAfCL09SZHd7/5'
    '3Ht//FpfT3L03T/99V33uSOpZHb32ZvvvvXi7puv3nrxW7vffuW9GzdHksnp3ed/50e/8Xo9riSn333z+TA+ENz/v+Hf/7+t/aX2'
    'T14QAAAAAAD8vxtIjSry3r/XD8qb/55jqayy/+4/dSA1rURv/5Naaro/ev/P//8fAAAAAICfgW8TuP8HAAAAAKDrsf4PAAAAAED3'
    'Y/0fAAAAAIDux/o/AAAAAADc/wMAAAAAgE8/nv8HAAAAAKD7sf4PAAAAAED3Y/0fAAAAAADu/wEAAAAAwKcfz/8DAAAAAND9WP8H'
    'AAAAAKD7+ev/x/pGE9r92uGRr4+Uhn8w/Prwo8PG0EtD5cF/Hrw5eGUwO/D6wFf63+//Tv+9fd/rW+sbTT+Xfkj9b/Wv1aq63Huj'
    '91d63ul5IfUfqc3UYvK3krry9cQriV+S755++7ElJVGqFMWX7cfLJUfkzZpjBfG82NwqWzubouLkSxVHVLfNsp3Ptko13K2ZtL60'
    'pHwt5ZhXyqLVPq3SZs+t5VbWc5n1lXsv5DIt9ygVM6sX13Pnc2uZh9ZWH1xZu5x5IHd5Tu4rRLjx4hfWMxcvXbgwZztm1cms5x5d'
    'b6aJSjGekrkvd//KpQvrmZmZuUJVmI4o5k151FxtqxiLX7q4+vCl3GwjR5mBYTx5V1o/N624E0Fl1Sqlx2siXxbmtshfq5reOTQO'
    'iKTZM/UTlu/pFf6+3KOZDsdmrEomenxYCmNnOq2vTCnu2P7sr5i22JO7n2Tf9aGZx45s5h0c3czaHb8zrc/MKO5O0NhyH7Na2Cht'
    'xyPTseaNbWrXrtdL9aba18JzBcvrFJV6o3htZnvlC8J7GtA4O6XqD86069VmwamZ5bzXik7N686x6J1u8g55aueCU4ttjEWmYqcW'
    '2zS7r+RFc0eWVO4gw5GzbvYtb0/DcPXJtD4/r7hmUIgtUS1Zxby1LarVUlHYe+N3xIqyd+tsPaFNfT8hxHUv03D/sMxeJ78mnGa6'
    'l8cFI5tR9dxE25rd2qpacpIIg5PuiYm0PjGhPJ2WNdrYEAYy8ZpsJHeoRcdyzHJQoLmCuSUDsf5gVa6WqpuRIdy+rpdvV/UHptud'
    'UXTo5bPR2IQ7Pp7Wp73x/2RkEMht0fDtLYZAfSh/xJmted7mplXz+n9wvhXLETK1LK6ZhZ38dSH3qo9u4+yJToOg6BXYHzL+cPPO'
    'LBYd/+KY6o8BKzix2KZY5ETs1GKbZivmpixe9NSMhdtU/dx4uzLZwnFKlWtecRqhsbVRVR8fV+Q800htvN4Wy7+ROhtWRLRSvR5V'
    'kwUylo6r+upU5xYPJrxGgweRUVfT0/qUN+GKSHsHmyLB4y1aOz55hq3qddersgGtLVHxSi7bVU7/XpPbMt6y5/rHel33WKeuu2GV'
    'S/7A3iqblXw2GtPto7LnGsGZRDdFw8di5xLd0mFoth9oO0dk9Z2V00C5bBVMp2RV7EjwaHwqaG5oN1Y2zYo/7za3NkuyYdWqsg6N'
    '2uG0PjqquLkga3mM/HsklqFM+/jjsplVdBoylg516mj1jwy/pcMPIT9y2E0flDV1KfoR5G+KBA+1+vjxN3Rom2LN2QnPrHH9c6pD'
    'k2UPdJrt7cKGKNbK/jgJgwddRQtme/dhOWQbG8LAgfigbSR/xM/MSE23L/bCSKdZpt6R7XBM2NracGSWaaQ2XkdaDQN7tlG8WBcp'
    'm1dEWTa+MaTq9+jtClGfdoOXYbdvMK3ruuLKCTdIDP4MxbLuMLF6n3jeB4Md1t0TVvV6GJGzUHBdFc49Bce7BNvXF7LGyQFV/9xo'
    '2y5bCUZbVr4OusP9clzVZEcNUuXfgXj3DNL2N/GOMKthpOMs2JwsWza7/0aGMd+n6itjbQsvrzu90stA/yNpVR8bU56ShZeJ9Ze+'
    'ePHrV6z2hhBOq7pvXpYa82qnMlRFwar6DV8PpN2B3rRfCPd6UIp6cv1FjZWinthhoDQvnZufdnO2N2IKovPkHBzp1V9Pp7LLy0iv'
    '7PVA705KFn01cpFavza1e1pckradxJujpn7tErmFC+/c6tej9cvQZKeJqXFq4b2qF0y5y4q8DL0ncoPqbQgDyRa3ol5yu0I3x2G9'
    'zJnIPNW8u9x9+bVb7gszc5kveYUTxT1bF08tnpnPLs5nz3h7lMVV73K7smeXGYPn/wEAAAAA+BlY/+/7bOJY73cTWkVbHvmXkTdG'
    'Lo/cPvzV4dzQq0P24D8Mrg+ODuz0/0//U30v9J1LP5Z+v/e76SPUGgB8Ejz9hZNp/fRp5ZlcZOm4UBXFkpMX2yJ8YiCW9JkWS8mx'
    'HT7+k1HhmlWYEnmioJnYfLSgKh6vCdvZ+2zB3Ja5U7bMYn7DtDfie25axfix/kMYkccWCmalIMplUdxXusiK5N4HssKDwid8cnOq'
    'fvl05zX8WGU11vJjiQvuISOtLy83nvZprHEXrM0tUbHl0nPLxJMt18Zju8w2UluuFFpXbFHd9s5oX5sYq3er+i8vf9iyfiyv5vp+'
    'LHne63t9fgc8P6vqPObHY3485sdjfjzmx2N+POb3KXrMj9//AwAAAADQ/Xj+HwAAAACA7sf6PwAAAAAA3e9/AbLaQOY='
)
HTML_BYTES=zlib.decompress(base64.b64decode(_HTML_COMPRESSED_B64))
SEED_BYTES=zlib.decompress(base64.b64decode(_SEED_COMPRESSED_B64))
import sqlite3,json,threading,webbrowser,datetime,csv,io,secrets,math,sys
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs,quote
ROOT=Path(__file__).resolve().parent;DB=ROOT/'data/team.sqlite';TOKEN=secrets.token_hex(24)
def con():
 c=sqlite3.connect(DB,timeout=20);c.row_factory=sqlite3.Row;return c
def rows(c,q,a=()):return [dict(r) for r in c.execute(q,a)]
def date(v):
 d=datetime.date.fromisoformat(v)
 if d.isoformat()!=v:raise ValueError('日期须使用yyyy-mm-dd标准格式')
 return v
def num(v,lo=0,hi=100000):
 x=float(v)
 if not math.isfinite(x) or not lo<=x<=hi:raise ValueError('数字超出允许范围')
 return x
def legacy_init(c):
 for col,typ in [('status',"TEXT DEFAULT '在职'"),('joined',"TEXT DEFAULT '1900-01-01'"),('left_on',"TEXT DEFAULT ''")]:
  if col not in {r[1] for r in c.execute('pragma table_info(employees)')}:c.execute('alter table employees add column '+col+' '+typ)
 c.executescript("""CREATE TABLE IF NOT EXISTS kinds(name TEXT PRIMARY KEY,counts INTEGER,work INTEGER,leave_kind INTEGER,active INTEGER DEFAULT 1);
 CREATE TABLE IF NOT EXISTS holidays(day TEXT PRIMARY KEY,label TEXT);
 CREATE TABLE IF NOT EXISTS schedules(employee INTEGER,day TEXT,status TEXT,hours REAL,PRIMARY KEY(employee,day));
 CREATE TABLE IF NOT EXISTS actual_days(employee INTEGER,day TEXT,duty INTEGER DEFAULT 0,PRIMARY KEY(employee,day));
 CREATE TABLE IF NOT EXISTS manual(id INTEGER PRIMARY KEY,employee INTEGER,day TEXT,hours REAL,reason TEXT);
 CREATE TABLE IF NOT EXISTS allocations(id INTEGER PRIMARY KEY,manual_id INTEGER,day TEXT,hours REAL);
 CREATE TABLE IF NOT EXISTS holiday_plan(employee INTEGER,day TEXT,PRIMARY KEY(employee,day));
 CREATE TABLE IF NOT EXISTS leave_bases(employee INTEGER,asof TEXT,opening REAL,grant_days REAL,PRIMARY KEY(employee,asof));
 CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY,value TEXT);
 INSERT OR IGNORE INTO settings VALUES('cap','10');
 INSERT OR IGNORE INTO settings VALUES('daily','8');
 INSERT OR IGNORE INTO settings VALUES('start_date','2026-12-16');
 """)
 for r in c.execute('select distinct kind from records').fetchall():
  k=r[0]
  if c.execute('select 1 from deleted_kinds where name=?',(k,)).fetchone():continue
  leave=k not in ['在岗工时','三薪','备注','加班工时','补录工时','其他带薪工时','其他带薪假/工时'];c.execute('insert or ignore into kinds values(?,?,?,?,1)',(k,int(k not in ['备注','三薪','事假']),int(k in ['在岗工时','加班工时','补录工时','其他带薪工时']),int(leave)))
 for k,co,wo,le in [('在岗工时',1,1,0),('年假',1,0,1),('病假',1,0,1),('工伤假',1,0,1),('补录工时',1,1,0),('育儿假',1,0,1),('其他带薪假',1,0,1)]:
  if not c.execute('select 1 from deleted_kinds where name=?',(k,)).fetchone():c.execute('insert or ignore into kinds values(?,?,?,?,1)',(k,co,wo,le))
 if not c.execute("select 1 from settings where key='leave_single_v13'").fetchone():c.execute('insert or ignore into leave_bases select employee,asof,opening,grant_days from annual')
 c.commit()
def v21_active(c,e,d):
 r=c.execute('select * from employees where id=?',(e,)).fetchone()
 if not r:raise ValueError('员工不存在')
 return d>=r['joined'] and (not r['left_on'] or d<=r['left_on'])
def eligible(c,e,d):
 date(d)
 if not active(c,e,d):raise ValueError('日期不在员工入离职区间内（离职日当天可登记）')
def effective(c):
 rs=rows(c,'select * from records')
 for a in rows(c,'select a.*,m.employee from allocations a join manual m on m.id=a.manual_id'):rs.append({'employee':a['employee'],'day':a['day'],'kind':'补录工时','value':str(a['hours']),'source':'手工分配 #'+str(a['manual_id'])})
 return rs
def val(v):
 try:return float(v)
 except:return 0
def check_day(c,e,d):
 ks={r['name']:r for r in rows(c,'select * from kinds')};total=0
 for r in effective(c):
  if r['employee']==e and r['day']==d:
   k=ks.get(r['kind']);v=val(r['value'])
   if r['kind']=='年假' and abs(v/4-round(v/4))>1e-7:raise ValueError('年假必须按4小时（0.5天）递增')
   if k and k['counts']:total+=v
 cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
 if total>cap+1e-7:raise ValueError(f'{d} 当天合计 {total:g} 小时超过上限 {cap:g} 小时；请拆分手工分配')
def days(a,b):
 d=datetime.date.fromisoformat(a);end=datetime.date.fromisoformat(b)
 while d<=end:yield d.isoformat();d+=datetime.timedelta(days=1)
def legacy_statistics(c,a,b,cut):
 date(a);date(b);date(cut)
 if a>b:raise ValueError('起始日不能晚于截止日')
 ks={r['name']:r for r in rows(c,'select * from kinds')};hol={r['day'] for r in rows(c,'select * from holidays')};rs=effective(c);by={}
 for r in rs:by.setdefault((r['employee'],r['day']),[]).append(r)
 sched={(r['employee'],r['day']):r for r in rows(c,'select * from schedules')};dut={(r['employee'],r['day']):r['duty'] for r in rows(c,'select * from actual_days')};plans={(r['employee'],r['day']) for r in rows(c,'select * from holiday_plan')};out=[]
 def calculation(e,d,project):
  existing=by.get((e,d),[])
  if existing or (e,d) in dut:
   hrs=sum(val(r['value']) for r in existing if ks.get(r['kind'],{}).get('counts'));work=sum(val(r['value']) for r in existing if ks.get(r['kind'],{}).get('work'));leave=sum(val(r['value']) for r in existing if r['kind']=='年假')
   return hrs,work,leave,int(bool(dut.get((e,d),0))),False
  if project and d>cut:
   s=sched.get((e,d))
   if s:
    on=s['status'] in ['在岗','在岗-值班'];leave=s['hours'] if s['status']=='年假' else 0;k=ks.get('在岗工时' if on else s['status'],{});h=s['hours'] if s['status']!='休' and k.get('counts') else 0
    return h,s['hours'] if on and k.get('work') else 0,leave,int(s['status']=='在岗-值班'),True
  return 0,0,0,0,False
 for e in rows(c,'select * from employees order by id'):
  r={'employee':e['id'],'name':e['name'],'actual_regular':0,'actual_triple':0,'projected_regular':0,'projected_triple':0,'actual_duty':0,'actual_weekend':0,'projected_duty':0,'projected_weekend':0,'actual_triple_days':0,'projected_triple_days':0,'missing_schedule':0,'leave_balance':None,'projected_leave_balance':None,'leave_base':None,'warning':''}
  for d in days(a,b):
   if not active(c,e['id'],d):continue
   h,w,l,du,pr=calculation(e['id'],d,True);actual=not pr
   for prefix in (['projected']+(['actual'] if actual else [])):
    r[prefix+('_triple' if d in hol else '_regular')]+=h;r[prefix+'_duty']+=du;r[prefix+'_weekend']+=du*int(datetime.date.fromisoformat(d).weekday()>=5);r[prefix+'_triple_days']+=int(d in hol and w>0)
   if d>cut and (e['id'],d) not in by and (e['id'],d) not in sched and (e['id'],d) not in dut:r['missing_schedule']+=1
  base=c.execute('select * from leave_bases where employee=? and asof<=? order by asof desc limit 1',(e['id'],b)).fetchone()
  if base:
   used=0;forecast=0
   for d in days((datetime.date.fromisoformat(base['asof'])+datetime.timedelta(days=1)).isoformat(),b):
    if not active(c,e['id'],d):continue
    h,w,l,du,pr=calculation(e['id'],d,True);forecast+=l
    if not pr:used+=l
   r['leave_base']=dict(base);r['leave_balance']=base['opening']+base['grant_days']-used/8;r['projected_leave_balance']=base['opening']+base['grant_days']-forecast/8
  else:r['warning']='无可用年假基准'
  out.append(r)
 return out
def legacy_post(c,path,d):
 if path=='/api/employee':
  name=str(d['name']).strip();join=date(d['joined']);left=d.get('left_on','');status=d['status']
  if not name or status not in ['在职','即将入职','离职']:raise ValueError('姓名或状态无效')
  if left:date(left)
  if left and left<join:raise ValueError('离职日不能早于入职日')
  if status=='离职' and not left:raise ValueError('离职员工须填写离职日')
  if status!='离职' and left:raise ValueError('在职或即将入职员工请清空离职日')
  if status!='离职':status='即将入职' if join>today() else '在职'
  if d.get('id'):c.execute('update employees set name=?,status=?,joined=?,left_on=? where id=?',(name,status,join,left,int(d['id'])))
  else:c.execute('insert into employees(name,status,joined,left_on) values(?,?,?,?)',(name,status,join,left))
 elif path=='/api/kind':
  name=str(d['name']).strip()
  if not name:raise ValueError('属性名称不能为空')
  if name in ['三薪','备注'] and d['counts']:raise ValueError('三薪是历史标记、备注不是数值，不能计入总工时')
  c.execute('insert or replace into kinds values(?,?,?,?,?)',(name,int(bool(d['counts'])),int(bool(d['work'])),int(bool(d['leave_kind'])),int(bool(d['active']))))
 elif path=='/api/period':
  a=date(d['start']);b=date(d['end']);t=num(d['target'])
  if a>b:raise ValueError('周期日期无效')
  if d.get('id'):c.execute('update periods set start=?,end=?,target=?,label=? where id=?',(a,b,t,a+'~'+b,int(d['id'])))
  else:c.execute('insert into periods(start,end,target,label) values(?,?,?,?)',(a,b,t,a+'~'+b))
 elif path=='/api/holiday':
  dt=date(d['day'])
  if d.get('delete'):c.execute('delete from holidays where day=?',(dt,));c.execute('delete from holiday_plan where day=?',(dt,))
  else:
   c.execute('insert or replace into holidays values(?,?)',(dt,str(d.get('label','法定假日'))));c.execute("insert or ignore into holiday_plan select employee,day from schedules where day=? and status in ('在岗','在岗-值班')",(dt,))
 elif path=='/api/save':
  e=int(d['employee']);dt=date(d['day']);eligible(c,e,dt)
  for r in d['items']:
   k=r['kind'];old=c.execute('select * from kinds where name=?',(k,)).fetchone()
   if not old:raise ValueError('未知工时属性')
   v=str(r['value']).strip()
   if v and k!='备注':num(v,0,24)
   if not old['active']:
    stored=c.execute('select value from records where employee=? and day=? and kind=?',(e,dt,k)).fetchone()
    if not stored or v!=stored[0]:raise ValueError('不能新增或修改已停用属性，请在基础维护启用')
   if v:c.execute('insert or replace into records values(?,?,?,?,?)',(e,dt,k,v,'网页维护'))
   else:c.execute('delete from records where employee=? and day=? and kind=?',(e,dt,k))
  c.execute('insert or replace into actual_days values(?,?,?)',(e,dt,int(bool(d.get('duty')))));check_day(c,e,dt)
 elif path=='/api/manual':
  if d.get('delete'):
   mid=int(d['id'])
   if c.execute('select 1 from allocations where manual_id=?',(mid,)).fetchone():raise ValueError('请先撤回所有分配再删除手工记录')
   c.execute('delete from manual where id=?',(mid,));return
  e=int(d['employee']);dt=date(d['day']);eligible(c,e,dt);h=num(d['hours'],0.01,24)
  if d.get('id'):
   mid=int(d['id']);allocated=c.execute('select coalesce(sum(hours),0) from allocations where manual_id=?',(mid,)).fetchone()[0]
   if h<allocated:raise ValueError('总小时不能小于已分配小时')
   old=c.execute('select employee from manual where id=?',(mid,)).fetchone()
   if allocated and old[0]!=e:raise ValueError('已分配记录不能更换员工')
   c.execute('update manual set employee=?,day=?,hours=?,reason=? where id=?',(e,dt,h,str(d['reason']),mid))
  else:c.execute('insert into manual(employee,day,hours,reason) values(?,?,?,?)',(e,dt,h,str(d['reason'])))
 elif path=='/api/allocate':
  mid=int(d['manual_id']);m=c.execute('select * from manual where id=?',(mid,)).fetchone()
  if not m:raise ValueError('手工记录不存在')
  if d.get('delete'):
   c.execute('delete from allocations where id=? and manual_id=?',(int(d['id']),mid))
  else:
   dt=date(d['day']);eligible(c,m['employee'],dt);h=num(d['hours'],1e-9,24);used=c.execute('select coalesce(sum(hours),0) from allocations where manual_id=?',(mid,)).fetchone()[0]
   if used+h>m['hours']+1e-7:raise ValueError('分配小时超过手工记录总小时')
   c.execute('insert into allocations(manual_id,day,hours) values(?,?,?)',(mid,dt,h));check_day(c,m['employee'],dt)
 elif path=='/api/leave':c.execute('insert or replace into leave_bases values(?,?,?,?)',(int(d['employee']),date(d['asof']),num(d['opening'],-1000),num(d['grant_days'],-1000)))
 elif path=='/api/schedule':
  e=int(d['employee']);a=date(d['start']);b=date(d['end']);st=d['status'];h=num(d['hours'],0,24)
  if a>b or (datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days>366:raise ValueError('排班区间须在一年以内')
  if st not in ['在岗-值班','在岗','休','年假','病假']:raise ValueError('排班状态无效')
  if st=='年假' and abs(h/4-round(h/4))>1e-7:raise ValueError('年假排班按4小时递增')
  cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
  if h>cap:raise ValueError('排班小时超过日上限')
  for dt in days(a,b):
   if d.get('weekdays') and datetime.date.fromisoformat(dt).weekday()>=5:continue
   eligible(c,e,dt)
   if d.get('delete'):c.execute('delete from schedules where employee=? and day=?',(e,dt))
   else:c.execute('insert or replace into schedules values(?,?,?,?)',(e,dt,st,0 if st=='休' else h))
   c.execute('delete from holiday_plan where employee=? and day=?',(e,dt))
   if not d.get('delete') and st in ['在岗','在岗-值班'] and h>0 and c.execute('select 1 from holidays where day=?',(dt,)).fetchone():c.execute('insert or ignore into holiday_plan values(?,?)',(e,dt))
 elif path=='/api/plan':
  e=int(d['employee']);dt=date(d['day']);eligible(c,e,dt)
  if not c.execute('select 1 from holidays where day=?',(dt,)).fetchone():raise ValueError('不是基础维护中的三薪日')
  if d.get('delete'):
   c.execute('delete from holiday_plan where employee=? and day=?',(e,dt));c.execute('delete from schedules where employee=? and day=?',(e,dt))
  else:
   h=num(d['hours'],0.01,24);c.execute('insert or replace into holiday_plan values(?,?)',(e,dt));c.execute('insert or replace into schedules values(?,?,?,?)',(e,dt,'在岗-值班',h))
 elif path=='/api/settings':
  if 'cap' in d:c.execute("update settings set value=? where key='cap'",(str(num(d['cap'],1,24)),))
  if 'start_date' in d:c.execute("insert or replace into settings values('start_date',?)",(date(d['start_date']),))
 else:raise ValueError('未知操作')
def legacy_state(c):return {t:rows(c,'select * from '+t) for t in ['employees','periods','kinds','holidays','schedules','actual_days','manual','allocations','holiday_plan','leave_bases','settings']}|{'records':effective(c),'base_records':rows(c,'select * from records')}

def v21_today():return datetime.date.today().isoformat()
def yesterday():return (datetime.date.fromisoformat(today())-datetime.timedelta(days=1)).isoformat()

def migrate_attribute_catalog(c):
 c.execute('create table if not exists settings(key TEXT PRIMARY KEY,value TEXT)')
 if c.execute("select 1 from settings where key='attribute_catalog_v2'").fetchone():return
 old_kind=c.execute("select * from kinds where name='上班工时'").fetchone() if c.execute("select 1 from sqlite_master where name='kinds' and type='table'").fetchone() else None
 if old_kind:
  c.execute('insert or ignore into kinds values(?,?,?,?,?)',('在岗工时',old_kind['counts'],old_kind['work'],old_kind['leave_kind'],old_kind['active']))
 for r in rows(c,"select * from records where kind='上班工时'"):
  target=c.execute("select * from records where employee=? and day=? and kind='在岗工时'",(r['employee'],r['day'])).fetchone()
  if target:
   # Both formerly counted independently; retain the same total after canonical rename.
   value=str(val(target['value'])+val(r['value']));source=target['source']+' / 旧上班工时迁移: '+r['source']
   c.execute("update records set value=?,source=? where employee=? and day=? and kind='在岗工时'",(value,source,r['employee'],r['day']))
   c.execute("delete from records where employee=? and day=? and kind='上班工时'",(r['employee'],r['day']))
  else:c.execute("update records set kind='在岗工时' where employee=? and day=? and kind='上班工时'",(r['employee'],r['day']))
 if c.execute("select 1 from sqlite_master where name='kinds' and type='table'").fetchone():
  c.execute("delete from kinds where name='上班工时'")
  for k in ['加班工时','其他带薪工时','事假','备注']:
   used=any((str(r['value']).strip() not in ['', '0', '0.0'] if k=='备注' else abs(val(r['value']))>1e-9) for r in rows(c,'select value from records where kind=?',(k,)))
   if used:c.execute('update kinds set active=0 where name=?',(k,))
   else:c.execute('delete from records where kind=?',(k,));c.execute('delete from kinds where name=?',(k,))
   c.execute('insert or ignore into deleted_kinds values(?)',(k,))
 c.execute("insert or ignore into deleted_kinds values('上班工时')")
 c.execute("insert or replace into settings values('attribute_catalog_v2','1')")


def archive_leave_record(c,kind,row,reason):
 c.execute('insert into leave_archive(kind,employee,content,reason,created_at) values(?,?,?,?,?)',(kind,row['employee'],json.dumps(dict(row),ensure_ascii=False),reason,datetime.datetime.now().isoformat(timespec='seconds')))
def migrate_single_leave(c):
 c.execute('create table if not exists leave_archive(id INTEGER PRIMARY KEY,kind TEXT,employee INTEGER,content TEXT,reason TEXT,created_at TEXT)')
 bases=rows(c,'select * from leave_bases order by employee,asof desc')
 kept={}
 for row in bases:
  if row['employee'] not in kept:kept[row['employee']]=row
  else:
   archive_leave_record(c,'基准',row,'同员工多条基准：保留基准日最新的一条，其余归档不计入余额')
   c.execute('delete from leave_bases where employee=? and asof=?',(row['employee'],row['asof']))
 grants=rows(c,'select * from leave_grants order by employee,day desc,id desc');seen=set()
 for row in grants:
  base=kept.get(row['employee'])
  if not base or row['day']<=base['asof']:
   archive_leave_record(c,'增加',row,'无有效唯一基准，或增加日期不严格晚于基准日：归档等待核对')
   c.execute('delete from leave_grants where id=?',(row['id'],));continue
  if row['employee'] in seen:
   archive_leave_record(c,'增加',row,'同员工多条增加：保留日期最新的有效一条，金额不自动累加，其余归档')
   c.execute('delete from leave_grants where id=?',(row['id'],));continue
  seen.add(row['employee'])
 c.execute('create unique index if not exists unique_leave_base_employee on leave_bases(employee)')
 c.execute('create unique index if not exists unique_leave_grant_employee on leave_grants(employee)')
 c.execute("insert or replace into settings values('leave_single_v13','1')")

def v21_init(c):
 c.executescript("""CREATE TABLE IF NOT EXISTS actual_status(employee INTEGER,day TEXT,status TEXT,PRIMARY KEY(employee,day));
 CREATE TABLE IF NOT EXISTS period_overrides(period_id INTEGER PRIMARY KEY,weekday_override INTEGER,target_override REAL);
 CREATE TABLE IF NOT EXISTS deleted_kinds(name TEXT PRIMARY KEY);
 CREATE TABLE IF NOT EXISTS leave_grants(id INTEGER PRIMARY KEY,employee INTEGER,day TEXT,amount REAL,note TEXT,legacy_key TEXT UNIQUE);
 CREATE TABLE IF NOT EXISTS approvals(employee INTEGER,day TEXT,total REAL,cap REAL,reason TEXT,confirmed_at TEXT,PRIMARY KEY(employee,day));""")
 migrate_attribute_catalog(c)
 legacy_init(c)
 for b in rows(c,'select * from leave_bases where grant_days!=0'):
  c.execute('insert or ignore into leave_grants(employee,day,amount,note,legacy_key) values(?,?,?,?,?)',(b['employee'],b['asof'],b['grant_days'],'旧版基准后新增迁移，日期为原基准日，请核实',str(b['employee'])+'|'+b['asof']))
 c.execute('update leave_bases set grant_days=0');migrate_single_leave(c);sync_period_targets(c);c.commit()
def historical(dt):
 date(dt)
 if dt>=today():raise ValueError('工时登记/手工发生日/分配目标日仅允许今天之前的历史日期')
def future(dt):
 date(dt)
 if dt<today():raise ValueError('排班仅允许今天及之后，历史日期请通过工时登记维护')
def v21_day_total(c,e,dt):
 ks={k['name']:k for k in rows(c,'select * from kinds')}
 return sum(val(r['value']) for r in effective(c) if r['employee']==e and r['day']==dt and ks.get(r['kind'],{}).get('counts'))
def check_day(c,e,dt,confirmed=False,reason=''):
 total=day_total(c,e,dt);cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
 for r in effective(c):
  if r['employee']==e and r['day']==dt and r['kind']=='年假' and abs(val(r['value'])/4-round(val(r['value'])/4))>1e-7:raise ValueError('年假必须按4小时（0.5天）递增')
 if total>cap+1e-7:
  if not confirmed or not str(reason).strip():raise ValueError(f'{dt} 当日总工时 {total:g} 超过上限 {cap:g}；必须人工确认合理并填写原因，否则修改后再保存')
  c.execute('insert or replace into approvals values(?,?,?,?,?,?)',(e,dt,total,cap,str(reason).strip(),datetime.datetime.now().isoformat(timespec='seconds')))
 else:c.execute('delete from approvals where employee=? and day=?',(e,dt))

def v21_period_standard(c,a,b,pid=None):
 date(a);date(b)
 first=datetime.date.fromisoformat(a);last=datetime.date.fromisoformat(b)
 if first>last:raise ValueError('周期起始日期不能晚于截止日期')
 n=(last-first).days+1;weeks,remainder=divmod(n,7)
 auto_weekdays=weeks*5+sum(1 for i in range(remainder) if (first.weekday()+i)%7<5)
 holiday_rows=rows(c,'select day,label from holidays where day between ? and ? order by day',(a,b))
 working_holidays=[dict(h,weekday=datetime.date.fromisoformat(h['day']).weekday()) for h in holiday_rows if datetime.date.fromisoformat(h['day']).weekday()<5]
 weekend_holidays=[dict(h,weekday=datetime.date.fromisoformat(h['day']).weekday()) for h in holiday_rows if datetime.date.fromisoformat(h['day']).weekday()>=5]
 holidays=len(holiday_rows);override=c.execute('select * from period_overrides where period_id=?',(pid,)).fetchone() if pid is not None else None
 weekdays=override['weekday_override'] if override and override['weekday_override'] is not None else auto_weekdays
 calculated=max(0,weekdays-holidays)*8
 target=override['target_override'] if override and override['target_override'] is not None else calculated
 return {'weekdays':weekdays,'weekday_holidays':len(working_holidays),'eligible_weekdays':max(0,weekdays-holidays),'target':target,'auto_weekdays':auto_weekdays,'auto_target':max(0,auto_weekdays-holidays)*8,'calculated_target':calculated,'holiday_total':len(holiday_rows),'deduct_holidays':holidays,'working_holidays':len(working_holidays),'weekend_holidays':len(weekend_holidays),'weekday_holiday_dates':working_holidays,'weekend_holiday_dates':weekend_holidays,'manual_weekdays':bool(override and override['weekday_override'] is not None),'manual_target':bool(override and override['target_override'] is not None)}
def sync_period_targets(c):
 for p in rows(c,'select * from periods'):
  target=period_standard(c,p['start'],p['end'],p['id'])['target']
  if p['target']!=target:c.execute('update periods set target=? where id=?',(target,p['id']))


def schedule_options(c):
 options=['在岗-值班','在岗','休']
 for r in rows(c,'select * from kinds where active=1 and leave_kind=1 order by rowid'):
  if r['name'] not in options:options.append(r['name'])
 return options

def core_post(c,path,d):
 if path=='/api/schedule-batch':
  ids=d.get('employees')
  if not isinstance(ids,list) or not ids or len(ids)>1000 or any(type(e) is not int or e<=0 for e in ids):raise ValueError('至少选择一名有效员工')
  ids=list(dict.fromkeys(ids));affected=0;results=[]
  for e in ids:
   row=c.execute('select name from employees where id=?',(e,)).fetchone()
   if not row:raise ValueError('所选员工已不存在，请刷新后重选')
   try:r=post(c,'/api/schedule',dict(d,employee=e,delete=False))
   except ValueError as error:raise ValueError(row['name']+'：'+str(error))
   affected+=r['affected'];results.append({'employee':e,'name':row['name'],'affected':r['affected']})
  return {'affected':affected,'employees_count':len(ids),'per_employee':results}
 if path=='/api/schedule-clear':
  ids=d.get('employees')
  if not isinstance(ids,list) or not ids or len(ids)>1000 or any(type(e) is not int or e<=0 for e in ids):raise ValueError('至少选择一名有效员工')
  ids=list(dict.fromkeys(ids));a=date(d['start']);z=date(d['end']);future(a);future(z)
  if a>z or (datetime.date.fromisoformat(z)-datetime.date.fromisoformat(a)).days>366:raise ValueError('清除区间须有效且不超过一年')
  for e in ids:
   if not c.execute('select 1 from employees where id=?',(e,)).fetchone():raise ValueError('所选员工已不存在，请刷新后重选')
  kind=str(d.get('status','__ALL__'));known=set(schedule_options(c))|{r[0] for r in c.execute('select distinct status from schedules')}
  if kind!='__ALL__' and kind not in known:raise ValueError('请选择所有类型或有效排班类型')
  q='select employee,day,status from schedules where employee in ('+','.join('?' for _ in ids)+') and day between ? and ?';args=ids+[a,z]
  if kind!='__ALL__':q+=' and status=?';args.append(kind)
  removed=rows(c,q,args);plans_removed=0
  for r in removed:
   plans_removed+=c.execute('select count(*) from holiday_plan where employee=? and day=?',(r['employee'],r['day'])).fetchone()[0]
   c.execute('delete from schedules where employee=? and day=?',(r['employee'],r['day']));c.execute('delete from holiday_plan where employee=? and day=?',(r['employee'],r['day']))
  if kind=='__ALL__':
   plans_removed+=c.execute('select count(*) from holiday_plan where employee in ('+','.join('?' for _ in ids)+') and day between ? and ?',ids+[a,z]).fetchone()[0]
   c.execute('delete from holiday_plan where employee in ('+','.join('?' for _ in ids)+') and day between ? and ?',ids+[a,z])
  return {'affected':len(removed),'plans_removed':plans_removed,'employees_count':len(ids),'status':kind,'cells':[{'employee':r['employee'],'day':r['day']} for r in removed]}
 if path=='/api/schedule':
  e=int(d['employee']);a=date(d['start']);b=date(d['end']);future(a);future(b)
  if a>b or (datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days>366:raise ValueError('排班区间须有效且不超过一年')
  mask=d.get('weekday_mask')
  if mask is None:mask=list(range(5)) if d.get('weekdays') else list(range(7))
  if not isinstance(mask,list) or not mask or any(not isinstance(i,int) or isinstance(i,bool) or i<0 or i>6 for i in mask):raise ValueError('至少选择一个星期（周一至周日），且选择须有效')
  wanted=set(mask);selected=[dt for dt in days(a,b) if datetime.date.fromisoformat(dt).weekday() in wanted]
  if not selected:raise ValueError('所选日期区间内没有勾选星期对应的日期')
  delete=bool(d.get('delete'));st=str(d.get('status','休'));h=0
  if not delete:
   if st not in schedule_options(c):raise ValueError('排班状态须为在岗、在岗-值班、休或启用的假期工时属性')
   kind='在岗工时' if st in ['在岗','在岗-值班'] else st
   if st!='休' and not c.execute('select 1 from kinds where name=? and active=1',(kind,)).fetchone():raise ValueError('请先维护并启用对应工时属性：'+kind)
   h=0 if st=='休' else num(d['hours'],0,24)
   if st=='年假' and abs(h/4-round(h/4))>1e-7:raise ValueError('年假排班按4小时（0.5天）递增')
   cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
   if h>cap:raise ValueError('排班小时超过日上限')
  for dt in selected:
   eligible(c,e,dt)
   if delete:c.execute('delete from schedules where employee=? and day=?',(e,dt))
   else:c.execute('insert or replace into schedules values(?,?,?,?)',(e,dt,st,h))
   c.execute('delete from holiday_plan where employee=? and day=?',(e,dt))
   if not delete and st in ['在岗','在岗-值班'] and h>0 and c.execute('select 1 from holidays where day=?',(dt,)).fetchone():c.execute('insert or ignore into holiday_plan values(?,?)',(e,dt))
  return {'affected':len(selected),'employee':e,'status':st,'delete':delete}
 if path=='/api/period-change':
  pid=int(d['id']);p=c.execute('select * from periods where id=?',(pid,)).fetchone()
  if not p:raise ValueError('该周期已不存在，请刷新表格')
  auto=period_standard(c,p['start'],p['end']);number=num(d['weekdays'],0,4000000)
  if number!=int(number):raise ValueError('周一至周五天数必须为非负整数')
  weekdays=int(number)
  target=num(d['target'],0,100000000)
  weekday_override=weekdays if weekdays!=auto['auto_weekdays'] else None
  target_override=target if abs(target-max(0,weekdays-auto['deduct_holidays'])*8)>1e-7 else None
  if weekday_override is None and target_override is None:c.execute('delete from period_overrides where period_id=?',(pid,))
  else:c.execute('insert or replace into period_overrides values(?,?,?)',(pid,weekday_override,target_override))
  sync_period_targets(c);return
 if path=='/api/holiday-change':
  day=date(d['day']);label=str(d['label']).strip()
  if not label:raise ValueError('法定假日 / 三薪日名称不能为空')
  if not c.execute('select 1 from holidays where day=?',(day,)).fetchone():raise ValueError('该法定假日已不存在，请刷新表格或重新新增')
  c.execute('update holidays set label=? where day=?',(label,day));sync_period_targets(c);return
 if path=='/api/period':
  if d.get('delete'):
   if not d.get('confirmed'):raise ValueError('请确认删除周期')
   pid=int(d['id'])
   if not c.execute('select 1 from periods where id=?',(pid,)).fetchone():raise ValueError('该周期已不存在，请刷新列表')
   c.execute('delete from period_overrides where period_id=?',(pid,));c.execute('delete from periods where id=?',(pid,));return
  if d.get('id'):raise ValueError('周期顶部只支持新增；已有周期可删除后重新新增')
  a=date(d['start']);b=date(d['end']);calculated=period_standard(c,a,b)
  if c.execute('select 1 from periods where start=? and end=?',(a,b)).fetchone():raise ValueError('相同起止日期的周期已存在，不需重复新增')
  c.execute('insert into periods(start,end,target,label) values(?,?,?,?)',(a,b,calculated['target'],a+'~'+b));return
 if path=='/api/holiday':
  legacy_post(c,path,d);sync_period_targets(c);return
 if path=='/api/employee-change':
  old=c.execute('select * from employees where id=?',(int(d['id']),)).fetchone()
  if not old:raise ValueError('该员工已不存在，请刷新表格')
  legacy_post(c,'/api/employee',{'id':old['id'],'name':old['name'],'joined':d.get('joined',old['joined']),'status':d['status'],'left_on':d.get('left_on','')});return
 if path=='/api/employee' and not d.get('id') and not d.get('delete'):
  joined=date(d['joined']);legacy_post(c,path,dict(d,status='即将入职' if joined>today() else '在职',left_on=''));return
 if path=='/api/employee' and d.get('delete'):
  eid=int(d['id'])
  if not d.get('confirmed'):raise ValueError('请确认删除员工及其全部关联业务数据')
  c.execute('delete from allocations where manual_id in (select id from manual where employee=?)',(eid,))
  for tab in ['records','actual_days','manual','schedules','holiday_plan','leave_bases','leave_grants','annual','approvals']:c.execute('delete from '+tab+' where employee=?',(eid,))
  c.execute('delete from employees where id=?',(eid,));return
 if path=='/api/kind' and d.get('delete'):
  k=str(d['name'])
  if any((str(r['value']).strip()!='' if k=='备注' else abs(val(r['value']))>1e-9) for r in rows(c,'select value from records where kind=?',(k,))):raise ValueError('该属性已有非零历史登记，请先停用保留记录，或清除相应记录后再删除')
  if k=='补录工时' and c.execute('select 1 from allocations').fetchone():raise ValueError('有手工分配引用补录工时，请先撤回分配')
  states={'在岗工时':['在岗','在岗-值班'],'年假':['年假'],'病假':['病假']}.get(k,[])
  if any(c.execute('select 1 from schedules where status=?',(st,)).fetchone() for st in states):raise ValueError('该属性被排班引用，请先清除相应排班或停用属性')
  c.execute('delete from records where kind=?',(k,));c.execute('delete from kinds where name=?',(k,));c.execute('insert or ignore into deleted_kinds values(?)',(k,));return
 if path in ['/api/kind-add','/api/kind-change']:
  name=str(d['name']).strip();exists=c.execute('select 1 from kinds where name=?',(name,)).fetchone()
  if path=='/api/kind-add' and exists:raise ValueError('该属性已经存在，请在表格对应行保存变更，不要重复新增')
  if path=='/api/kind-change' and not exists:raise ValueError('该属性已不存在，请刷新表格或使用顶部新增')
  legacy_post(c,'/api/kind',dict(d,name=name));c.execute('delete from deleted_kinds where name=?',(name,));return
 if path=='/api/kind':
  legacy_post(c,path,d);c.execute('delete from deleted_kinds where name=?',(str(d['name']).strip(),));return
 if path in ['/api/save','/api/allocate']:
  if path=='/api/allocate':
   mid=int(d['manual_id']);m=c.execute('select * from manual where id=?',(mid,)).fetchone()
   if not m:raise ValueError('手工记录不存在')
   if d.get('delete'):
    a=c.execute('select * from allocations where id=? and manual_id=?',(int(d['id']),mid)).fetchone()
    if not a:raise ValueError('分配不存在')
    c.execute('delete from allocations where id=?',(a['id'],));c.execute('delete from approvals where employee=? and day=?',(m['employee'],a['day']));return
   e=m['employee'];dt=date(d['day']);historical(dt);eligible(c,e,dt)
   if not c.execute("select 1 from kinds where name='补录工时' and active=1").fetchone():raise ValueError('请先启用补录工时属性')
   h=num(d['hours'],1e-9,24);used=c.execute('select coalesce(sum(hours),0) from allocations where manual_id=?',(mid,)).fetchone()[0]
   if used+h>m['hours']+1e-7:raise ValueError('分配小时超过手工记录总小时')
   c.execute('insert into allocations(manual_id,day,hours) values(?,?,?)',(mid,dt,h))
  else:
   e=int(d['employee']);dt=date(d['day']);historical(dt);eligible(c,e,dt)
   for r in d['items']:
    k=str(r['kind']);old=c.execute('select * from kinds where name=?',(k,)).fetchone()
    if not old:raise ValueError('未知工时属性')
    v=str(r['value']).strip()
    if k!='备注':v=str(num(v or 0,0,24))
    stored=c.execute('select value from records where employee=? and day=? and kind=?',(e,dt,k)).fetchone()
    if not old['active'] and (not stored or val(v)!=val(stored[0]) or (k=='备注' and v!=stored[0])):raise ValueError('停用属性不能新增或修改，请先启用')
    if v:c.execute('insert or replace into records values(?,?,?,?,?)',(e,dt,k,v,'网页维护'))
    else:c.execute('delete from records where employee=? and day=? and kind=?',(e,dt,k))
   c.execute('insert or replace into actual_days values(?,?,?)',(e,dt,int(bool(d.get('duty')))))
  check_day(c,e,dt,bool(d.get('confirmed')),d.get('reason',''));return
 if path=='/api/manual':
  if not d.get('delete'):
   historical(d['day'])
   if d.get('id') and not c.execute('select 1 from manual where id=?',(int(d['id']),)).fetchone():raise ValueError('编辑的手工记录已不存在，请重新选择')
  legacy_post(c,path,d);return
 if path=='/api/leave':
  e=int(d['employee']);dt=date(d['asof'])
  if not c.execute('select 1 from employees where id=?',(e,)).fetchone():raise ValueError('员工不存在')
  base=c.execute('select * from leave_bases where employee=?',(e,)).fetchone();grant=c.execute('select * from leave_grants where employee=?',(e,)).fetchone()
  if d.get('delete'):
   if not base or base['asof']!=dt:raise ValueError('该基准已不存在或已变化，请刷新')
   if grant:raise ValueError('该员工仍有年假增加记录，请先删除增加记录，再删除唯一基准')
   c.execute('delete from leave_bases where employee=?',(e,))
  else:
   opening=num(d['opening'],-1000)
   if grant and grant['day']<=dt:raise ValueError('新基准日须早于该员工已有增加日期，请先变更或删除增加记录')
   c.execute('delete from leave_bases where employee=?',(e,));c.execute('insert into leave_bases values(?,?,?,0)',(e,dt,opening))
  return {'employee':e,'asof':dt,'operation':'deleted' if d.get('delete') else 'updated' if base else 'created'}
 if path=='/api/grant':
  if d.get('delete'):
   if not c.execute('select 1 from leave_grants where id=?',(int(d['id']),)).fetchone():raise ValueError('该增加记录已不存在，请刷新')
   c.execute('delete from leave_grants where id=?',(int(d['id']),));return
  e=int(d['employee']);dt=date(d['day']);amount=num(d['amount'],.01,1000)
  if not c.execute('select 1 from employees where id=?',(e,)).fetchone():raise ValueError('员工不存在')
  base=c.execute('select * from leave_bases where employee=?',(e,)).fetchone()
  if not base:raise ValueError('请先为该员工保存唯一年假基准')
  if dt<=base['asof']:raise ValueError('年假增加日期必须严格晚于该员工的基准日（不能等于或早于基准日）')
  existing=c.execute('select * from leave_grants where employee=?',(e,)).fetchone();record=None
  if d.get('id'):
   record=c.execute('select * from leave_grants where id=?',(int(d['id']),)).fetchone()
   if not record:raise ValueError('编辑的增加记录已不存在，请刷新')
   if record['employee']!=e:raise ValueError('变更增加记录不能换员工，请分别维护各员工的唯一记录')
  if existing:
   c.execute('update leave_grants set day=?,amount=?,note=? where id=?',(dt,amount,str(d.get('note','')),existing['id']));gid=existing['id']
  else:
   cursor=c.execute('insert into leave_grants(employee,day,amount,note) values(?,?,?,?)',(e,dt,amount,str(d.get('note',''))));gid=cursor.lastrowid
  return {'employee':e,'id':gid,'operation':'updated' if existing else 'created'}
 if path in ['/api/schedule','/api/plan']:
  if path=='/api/plan':future(d['day']);a=b=d['day'];st='在岗-值班'
  else:a=d['start'];b=d['end'];future(a);future(b);st=d['status']
  if not d.get('delete'):
   kind='在岗工时' if st in ['在岗','在岗-值班'] else st
   if st!='休' and not c.execute('select 1 from kinds where name=? and active=1',(kind,)).fetchone():raise ValueError('请先维护并启用对应工时属性：'+kind)
  if path=='/api/plan' and not d.get('delete'):
   cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
   if num(d['hours'],.01,24)>cap:raise ValueError('未来三薪日计划不能超过日上限')
  legacy_post(c,path,d);return
 legacy_post(c,path,d)

def validate_actual_status(c,e,d,status):
 eligible(c,e,d);historical(d)
 old=c.execute('select status from actual_status where employee=? and day=?',(e,d)).fetchone()
 if not status or (status not in schedule_options(c) and (not old or old['status']!=status)):raise ValueError('必须标记当日状态：休、在岗、在岗-值班或启用的假期属性')

def v21_allocation_recommendations(c,manual_id):
 mid=int(manual_id);m=c.execute('select * from manual where id=?',(mid,)).fetchone()
 if not m:raise ValueError('手工记录已不存在，请刷新')
 if m['day']>=today():raise ValueError('只能分配历史日期发生的手工记录')
 used=c.execute('select coalesce(sum(hours),0) from allocations where manual_id=?',(mid,)).fetchone()[0]
 remaining=max(0,m['hours']-used);cap=float(c.execute("select value from settings where key='cap'").fetchone()[0]);target=min(10,cap)
 end=datetime.date.fromisoformat(yesterday());start=datetime.date.fromisoformat(today())-datetime.timedelta(days=15)
 who=c.execute('select name from employees where id=?',(m['employee'],)).fetchone()
 if not who:raise ValueError('来源员工已不存在')
 response={'manual_id':mid,'employee':m['employee'],'name':who['name'],'source_day':m['day'],'remaining':remaining,'window_start':start.isoformat(),'window_end':end.isoformat(),'target':target,'configured_cap':cap,'items':[],'blocked':''}
 k=c.execute("select active,counts from kinds where name='补录工时'").fetchone()
 if not k or not k['active'] or not k['counts']:
  response['blocked']='请先启用补录工时属性，并勾选计入总工时，才能推荐补足日期';return response
 if remaining<=1e-7:return response
 if remaining<.01-1e-9:response['blocked']='来源剩余少于最小可分配0.01小时，请核对或调整手工记录';return response
 ks={r['name']:r for r in rows(c,'select * from kinds')};by={}
 for r in effective(c):
  if r['employee']==m['employee'] and start.isoformat()<=r['day']<=end.isoformat():by.setdefault(r['day'],[]).append(r)
 statuses={r['day'] for r in rows(c,'select day from actual_status where employee=?',(m['employee'],))};markers={r['day'] for r in rows(c,'select day from actual_days where employee=?',(m['employee'],))};hol={r['day'] for r in rows(c,'select day from holidays')}
 for day in days(start.isoformat(),end.isoformat()):
  if not active(c,m['employee'],day):continue
  records=by.get(day,[]);total=sum(val(r['value']) for r in records if ks.get(r['kind'],{}).get('counts'))
  if not math.isfinite(total):continue
  capacity=target-total
  if capacity<.01-1e-9:continue
  registered=bool(records) or day in markers or day in statuses
  response['items'].append({'day':day,'total':round(total,8),'capacity':round(capacity,8),'suggested':round(min(capacity,remaining),8),'registered':registered,'status_marked':day in statuses,'triple':day in hol})
 response['items'].sort(key=lambda x:(not x['registered'],-datetime.date.fromisoformat(x['day']).toordinal()))
 return response

def v21_post(c,path,d):
 if path=='/api/plan-batch':
  ids=d.get('employees')
  if not isinstance(ids,list) or not ids or len(ids)>1000 or any(type(e) is not int or e<=0 for e in ids):raise ValueError('请勾选至少一名有效预排员工')
  ids=list(dict.fromkeys(ids));day=date(d['day']);future(day);hours=num(d['hours'],.01,24)
  for e in ids:
   row=c.execute('select name from employees where id=?',(e,)).fetchone()
   if not row:raise ValueError('所选员工已不存在，请刷新')
   try:post(c,'/api/plan',dict(d,employee=e,day=day,hours=hours))
   except ValueError as error:raise ValueError(row['name']+'：'+str(error))
  return {'employees':ids,'employees_count':len(ids),'day':day,'hours':hours}
 if path=='/api/allocate' and d.get('recommended') and not d.get('delete'):
  rec=allocation_recommendations(c,d['manual_id'])
  if rec['blocked']:raise ValueError(rec['blocked'])
  if rec['remaining']<=1e-7:raise ValueError('这条手工工时已全部分配，请选择其他记录')
  target=next((x for x in rec['items'] if x['day']==d['day']),None)
  if not target:raise ValueError('目标日已不在近15天可增加工时推荐内，请刷新推荐')
  amount=num(d['hours'],1e-9,24)
  if d.get('expected_total') is not None and abs(float(d['expected_total'])-target['total'])>1e-7:raise ValueError('目标日工时已变化，请刷新推荐后再保存')
  if amount>target['capacity']+1e-7:raise ValueError('分配小时超过目标日可增加工时，请重新选择或修改小时')
  if amount>rec['remaining']+1e-7:raise ValueError('来源剩余手工工时不足，不能分配超过剩余的小时')
  core_post(c,path,d)
  current=c.execute('select * from manual where id=?',(rec['manual_id'],)).fetchone();used=c.execute('select coalesce(sum(hours),0) from allocations where manual_id=?',(rec['manual_id'],)).fetchone()[0]
  return {'manual_id':rec['manual_id'],'source_day':current['day'],'target_day':d['day'],'hours':amount,'remaining':round(max(0,current['hours']-used),8),'total':round(day_total(c,rec['employee'],d['day']),8)}
 if path in ['/api/save','/api/actual-status']:
  e=int(d['employee']);day=date(d['day']);status=str(d.get('status','')).strip();validate_actual_status(c,e,day,status)
  if path=='/api/save':core_post(c,path,dict(d,duty=status=='在岗-值班'))
  else:c.execute('insert or replace into actual_days values(?,?,?)',(e,day,int(status=='在岗-值班')))
  c.execute('insert or replace into actual_status values(?,?,?)',(e,day,status));return {'employee':e,'day':day,'status':status}
 if path=='/api/kind' and d.get('delete'):
  name=str(d['name']);states=['在岗','在岗-值班'] if name=='在岗工时' else [name]
  if any(c.execute('select 1 from actual_status where status=?',(s,)).fetchone() for s in states):raise ValueError('该工时属性被历史每日状态引用，请先停用保留历史记录')
 result=core_post(c,path,d)
 if path=='/api/employee' and d.get('delete'):
  c.execute('delete from actual_status where employee=?',(int(d['id']),));c.execute('delete from leave_archive where employee=?',(int(d['id']),))
 return result

def v21_daily_model(c,a,b,allow_long=False):
 date(a);date(b)
 if a>b or (not allow_long and (datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days>1095):raise ValueError('日期范围须有效且不超过三年')
 ks={k['name']:k for k in rows(c,'select * from kinds')};hol={h['day'] for h in rows(c,'select * from holidays')};by={}
 for r in effective(c):by.setdefault((r['employee'],r['day']),[]).append(r)
 duties={(x['employee'],x['day']):x['duty'] for x in rows(c,'select * from actual_days')};explicit={(x['employee'],x['day']):x['status'] for x in rows(c,'select * from actual_status')};sch={(x['employee'],x['day']):x for x in rows(c,'select * from schedules')};approval={(x['employee'],x['day']):x for x in rows(c,'select * from approvals')};cap=float(c.execute("select value from settings where key='cap'").fetchone()[0]);out=[]
 for e in rows(c,'select * from employees order by id'):
  cells=[]
  for dt in days(a,b):
   cell={'day':dt,'employee':e['id'],'source':'历史' if dt<today() else '排班','hours':0,'regular':0,'triple':0,'leave':0,'duty':0,'weekend':int(datetime.date.fromisoformat(dt).weekday()>=5),'triple_day':0,'status':'未登记' if dt<today() else '未排','missing':1,'warning':'','raw_hours':0,'included':True,'details':[],'status_marked':False,'hours_marked':False,'status_warning':''}
   if not active(c,e['id'],dt):cell.update(status='区间外',missing=0);cells.append(cell);continue
   if dt<today():
    rs=by.get((e['id'],dt),[]);exists=bool(rs) or (e['id'],dt) in duties or (e['id'],dt) in explicit
    if exists:
     raw=sum(val(r['value']) for r in rs if ks.get(r['kind'],{}).get('counts'));work=sum(val(r['value']) for r in rs if ks.get(r['kind'],{}).get('work'));leave=sum(val(r['value']) for r in rs if r['kind']=='年假');explicit_status=explicit.get((e['id'],dt));duty=int(explicit_status=='在岗-值班') if explicit_status else int(bool(duties.get((e['id'],dt))))
     ap=approval.get((e['id'],dt));allowed=raw<=cap+1e-7 or bool(ap and abs(ap['total']-raw)<1e-7 and ap['reason'])
     paid_leave=next((r['kind'] for r in rs if val(r['value'])>0 and ks.get(r['kind'],{}).get('leave_kind')),None)
     status=explicit_status or ('在岗-值班' if duty else '在岗' if work>0 else '年假' if leave>0 else paid_leave or '休')
     cell.update(status_marked=bool(explicit_status),hours_marked=any(r['kind'] not in ['备注','三薪','三薪日'] for r in rs),status_warning='' if explicit_status else '当日状态尚未标记',hours=raw if allowed else 0,raw_hours=raw,leave=leave if allowed else 0,duty=duty if allowed else 0,status=status,missing=0,included=allowed,warning=('超限已确认：'+ap['reason']) if raw>cap and allowed else '超限待确认：暂不计入统计，请在登记中确认或修改' if not allowed else '',details=[r['kind']+': '+r['value'] for r in rs if val(r['value']) or r['kind']=='备注'],triple_day=int(dt in hol and work>0 and allowed))
   else:
    s=sch.get((e['id'],dt))
    if s:
     st=s['status'];on=st in ['在岗','在岗-值班'];k=ks.get('在岗工时' if on else st,{});h=s['hours'] if st!='休' and k.get('counts') else 0
     cell.update(hours=h,raw_hours=h,leave=s['hours'] if st=='年假' else 0,duty=int(st=='在岗-值班'),status=st,missing=0,triple_day=int(dt in hol and on and s['hours']>0 and k.get('work')))
   cell['triple']=cell['hours'] if dt in hol else 0;cell['regular']=cell['hours'] if dt not in hol else 0;cells.append(cell)
  out.append({'employee':e['id'],'name':e['name'],'days':cells})
 return out
def v21_annual_actual_usage(c,e,a,z):
 if a>z:return {'hours':0,'today_recorded':False,'unconfirmed_days':0}
 grouped={}
 for r in effective(c):
  if r['employee']==e and a<=r['day']<=z:grouped.setdefault(r['day'],[]).append(r)
 cap=float(c.execute("select value from settings where key='cap'").fetchone()[0]);hours=0;today_recorded=False;pending=0
 for day,rs in grouped.items():
  if not active(c,e,day):continue
  total=day_total(c,e,day);ap=c.execute('select * from approvals where employee=? and day=?',(e,day)).fetchone()
  if total>cap+1e-7 and not (ap and abs(ap['total']-total)<1e-7 and ap['reason']):pending+=1;continue
  hours+=sum(val(r['value']) for r in rs if r['kind']=='年假')
  if day==today() and any(r['kind'] not in ['备注','三薪','三薪日'] for r in rs):today_recorded=True
 return {'hours':hours,'today_recorded':today_recorded,'unconfirmed_days':pending}
def v21_leave_result(c,e,end,projected):
 date(end);limit=end if projected else min(end,today())
 base=c.execute('select * from leave_bases where employee=? and asof<=?',(e,limit)).fetchone()
 if not base:return {'balance':None,'base':None,'added':0,'used':0,'planned':0,'note':'无已生效年假基准'}
 grant=c.execute('select * from leave_grants where employee=? and day>? and day<=?',(e,base['asof'],limit)).fetchone();added=grant['amount'] if grant else 0
 actual_end=min(end,today());actual=annual_actual_usage(c,e,base['asof'],actual_end);planned=0;notes=[]
 if projected and end>=today():
  a=max(today(),base['asof'])
  for r in rows(c,"select * from schedules where employee=? and status='年假' and day between ? and ?",(e,a,end)):
   if not active(c,e,r['day']):continue
   if r['day']==today() and actual['today_recorded']:
    notes.append('今天已有实际工时，今天的排班年假不重复扣减');continue
   planned+=r['hours']
 if actual['unconfirmed_days']:notes.append(str(actual['unconfirmed_days'])+' 个超限未确认日期未参与扣减，请在工时维护表核实')
 return {'balance':base['opening']+added-(actual['hours']+planned)/8,'base':dict(base),'added':added,'used':actual['hours'],'planned':planned,'note':'；'.join(notes)}
def v21_statistics(c,a,b,cut=None):
 out=[]
 for item in daily_model(c,a,b):
  cells=item['days'];act=[x for x in cells if x['source']=='历史'];actual=leave_result(c,item['employee'],b,False);proj=leave_result(c,item['employee'],b,True)
  r={'employee':item['employee'],'name':item['name'],'days':cells,'actual_regular':sum(x['regular'] for x in act),'actual_triple':sum(x['triple'] for x in act),'projected_regular':sum(x['regular'] for x in cells),'projected_triple':sum(x['triple'] for x in cells),'actual_duty':sum(x['duty'] for x in act),'actual_weekend':sum(x['duty']*x['weekend'] for x in act),'projected_duty':sum(x['duty'] for x in cells),'projected_weekend':sum(x['duty']*x['weekend'] for x in cells),'actual_triple_days':sum(x['triple_day'] for x in act),'projected_triple_days':sum(x['triple_day'] for x in cells),'missing_schedule':sum(x['missing'] for x in cells if x['source']=='排班'),'missing_actual':sum(x['missing'] for x in act),'leave_balance':actual['balance'],'projected_leave_balance':proj['balance'],'leave_base':actual['base'],'projected_leave_base':proj['base'],'leave_added':actual['added'],'leave_used':actual['used'],'projected_leave_added':proj['added'],'planned_leave_used':proj['planned'],'leave_note':actual.get('note',''),'projected_leave_note':proj.get('note',''),'warning':'无可用年假基准' if not actual['base'] else ''}
  out.append(r)
 return out
def v21_state(c):
 c.execute("update employees set status=case when joined>? then '即将入职' else '在职' end where status in ('在职','即将入职') and coalesce(left_on,'')=''",(today(),))
 sync_period_targets(c);result=legacy_state(c)
 result['periods']=[dict(p,**period_standard(c,p['start'],p['end'],p['id'])) for p in result['periods']]
 result.update(today=today(),yesterday=yesterday(),actual_status=rows(c,'select * from actual_status'),leave_archive=rows(c,'select * from leave_archive'),schedule_options=schedule_options(c),leave_grants=rows(c,'select * from leave_grants'),approvals=rows(c,'select * from approvals'))
 return result



def history_matrix(c,a=None,z=None,employee=None):
 yesterday_date=yesterday();configured=c.execute("select value from settings where key='start_date'").fetchone();configured=configured[0] if configured else '2026-12-16'
 candidates=[configured]
 for table in ['records','actual_status','actual_days','allocations']:
  row=c.execute('select min(day) from '+table+' where day<?',(today(),)).fetchone()
  if row[0]:candidates.append(row[0])
 default_start=min(candidates);start=date(a) if a else default_start;end=min(date(z),yesterday_date) if z else yesterday_date
 if start>=today() or start>end:
  if a or z:raise ValueError('工时维护表只显示今天之前；请填写有效的历史日期区间')
  return {'start':start,'end':end,'default_start':default_start,'days':[],'rows':[{'employee':r['id'],'name':r['name'],'days':[]} for r in rows(c,'select * from employees')]}
 rr=daily_model(c,start,end,True)
 if employee:rr=[r for r in rr if r['employee']==int(employee)]
 return {'start':start,'end':end,'default_start':default_start,'days':list(days(start,end)),'rows':rr}

def holiday_timeline(c,a,b):
 date(a);date(b)
 if a>b:raise ValueError('三薪日筛选起始日期不能晚于截止日期')
 result={r['id']:{'employee':r['id'],'name':r['name'],'days':[]} for r in rows(c,'select * from employees')}
 for h in rows(c,'select day from holidays where day between ? and ? order by day',(a,b)):
  for item in daily_model(c,h['day'],h['day']):result[item['employee']]['days'].extend(item['days'])
 return list(result.values())


def database_backup_bytes(c):
 if hasattr(sqlite3.Connection,'serialize'):
  dst=sqlite3.connect(':memory:')
  try:
   c.backup(dst)
   try:return dst.serialize()
   except (AttributeError,sqlite3.NotSupportedError):pass
  finally:dst.close()
 # Python3.10-compatible path. Only a private temporary copy is written, never the live database.
 import tempfile
 with tempfile.TemporaryDirectory(prefix='team_hours_backup_') as folder:
  path=Path(folder)/'backup.sqlite';dst=sqlite3.connect(path)
  try:c.backup(dst)
  finally:dst.close()
  return path.read_bytes()


TOOL_REVISION=31
OFFLINE_CHART_HASH='987554a0014ad7be585eccc91c4329d050b40c2c0ebd2e8ec84adca82c0eb843'
HOUR_SCALE=1000000000
BUSINESS_DATE_OVERRIDE=''
REQUEST_DAY=None
BIZ_TZ=datetime.timezone(datetime.timedelta(hours=8))
def audit_now():return datetime.datetime.now(BIZ_TZ).isoformat(timespec='seconds')
def ticks(v):
 from decimal import Decimal,ROUND_HALF_EVEN
 x=Decimal(str(v))
 if not x.is_finite():raise ValueError('数值必须有限')
 return int((x*HOUR_SCALE).to_integral_value(rounding=ROUND_HALF_EVEN))
def quantity(v):return ticks(v)/HOUR_SCALE


def days_input(v,lo,hi):
 from decimal import Decimal
 x=Decimal(str(v))
 if not x.is_finite() or x<Decimal(str(lo)) or x>Decimal(str(hi)):raise ValueError('年假天数超出允许范围')
 if x*HOUR_SCALE!=(x*HOUR_SCALE).to_integral_value():raise ValueError('年假天数最多支持9位小数')
 return int(x*HOUR_SCALE)/HOUR_SCALE

def same_number(a,z):
 from decimal import Decimal
 try:return Decimal(str(a))==Decimal(str(z))
 except:return False

def hours_input(v,lo=0,hi=24):
 from decimal import Decimal
 x=Decimal(str(v))
 if not x.is_finite() or x<Decimal(str(lo)) or x>Decimal(str(hi)):raise ValueError('小时超出允许范围')
 if x*HOUR_SCALE!=(x*HOUR_SCALE).to_integral_value():raise ValueError('工时最多支持9位小数；历史原值保留，新输入请使用纳小时精度')
 return int(x*HOUR_SCALE)/HOUR_SCALE
def val(v):
 try:return quantity(v)
 except:return 0

def today():
 if REQUEST_DAY:return REQUEST_DAY
 return BUSINESS_DATE_OVERRIDE or datetime.datetime.now(BIZ_TZ).date().isoformat()
def load_business_date(c):
 global BUSINESS_DATE_OVERRIDE
 row=c.execute("select value from settings where key='business_date_override'").fetchone()
 BUSINESS_DATE_OVERRIDE=row[0] if row else ''
 if BUSINESS_DATE_OVERRIDE:date(BUSINESS_DATE_OVERRIDE)

def interval_check(c,e,a,z,exclude=None):
 date(a)
 if z:date(z)
 if z and z<a:raise ValueError('离职日期不能早于入职日期')
 if not c.execute('select 1 from employees where id=?',(e,)).fetchone():raise ValueError('员工不存在')
 end=z or '9999-12-31'
 for r in rows(c,'select * from employment_intervals where employee=?',(e,)):
  if exclude and r['id']==exclude:continue
  if a<=(r['end'] or '9999-12-31') and r['start']<=end:raise ValueError('任职区段不能交叉或共用同一天；请先结束原开放区段')
def employment_summary(c,e):
 r=c.execute('select * from employment_intervals where employee=? order by start desc,id desc limit 1',(e,)).fetchone()
 if not r:return
 all_rows=rows(c,'select start,end from employment_intervals where employee=?',(e,));now=today();status='在职' if any(x['start']<=now and (not x['end'] or x['end']>=now) for x in all_rows) else '即将入职' if any(x['start']>now for x in all_rows) else '离职'
 c.execute('update employees set joined=?,left_on=?,status=? where id=?',(r['start'],r['end'],status,e))
def active(c,e,d):
 if not c.execute('select 1 from employees where id=?',(e,)).fetchone():raise ValueError('员工不存在')
 return bool(c.execute("select 1 from employment_intervals where employee=? and start<=? and (end='' or end>=?)",(e,d,d)).fetchone())

def credit_validate(c,e):
 total=0
 for r in c.execute('select day,sum(amount) amount from leave_credit_events where employee=? and cancelled=0 group by day order by day',(e,)):
  # Individual values are canonicalized before summing, not by a floating SQL aggregate.
  part=sum(ticks(x[0]) for x in c.execute('select amount from leave_credit_events where employee=? and day=? and cancelled=0',(e,r[0])))
  total+=part
  if total<0:raise ValueError('该变更会使某日累计增加数为负；请先撤回依赖的累计更正，再处理原增加')
 return total/HOUR_SCALE
def credit_summary(c,e):
 events=rows(c,'select * from leave_credit_events where employee=? and cancelled=0 order by day,id',(e,))
 if not events:c.execute('delete from leave_grants where employee=?',(e,));return 0
 total=credit_validate(c,e);last=events[-1];old=c.execute('select id from leave_grants where employee=?',(e,)).fetchone()
 if old:c.execute('update leave_grants set day=?,amount=?,note=? where employee=?',(last['day'],total,last['note'],e))
 else:c.execute('insert into leave_grants(employee,day,amount,note) values(?,?,?,?)',(e,last['day'],total,last['note']))
 return total

def holiday_map(c):
 hs=rows(c,'select * from holidays order by day');over={r['holiday_day']:r['observed_day'] for r in rows(c,'select * from holiday_compensations')};result=[];used={};originals={h['day'] for h in hs}
 for h in hs:
  if h['day'] not in over:continue
  d=date(over[h['day']])
  if datetime.date.fromisoformat(d).weekday()>=5:raise ValueError('标准扣减日期必须是周一至周五')
  if d in used:raise ValueError('多个法定假日不能使用同一扣减日，请调整补休日')
  used[d]=h['day'];result.append(dict(h,observed_day=d,observed_manual=True))
 for h in hs:
  if h['day'] in over:continue
  d=datetime.date.fromisoformat(h['day'])
  if d.weekday()<5:
   observed=h['day']
   if observed in used:raise ValueError('人工补休日与另一工作日法定假日冲突，请先调整补休日')
  else:
   d+=datetime.timedelta(days=1)
   while d.weekday()>=5 or d.isoformat() in originals or d.isoformat() in used:d+=datetime.timedelta(days=1)
   observed=d.isoformat()
  used[observed]=h['day'];result.append(dict(h,observed_day=observed,observed_manual=False))
 return sorted(result,key=lambda x:x['day'])
def period_standard(c,a,b,pid=None):
 date(a);date(b);start=datetime.date.fromisoformat(a);end=datetime.date.fromisoformat(b)
 if start>end:raise ValueError('周期起始日期不能晚于截止日期')
 n=(end-start).days+1;w,r=divmod(n,7);auto=w*5+sum((start.weekday()+i)%7<5 for i in range(r))
 mapped=holiday_map(c);inside=[x for x in mapped if a<=x['observed_day']<=b];original=[x for x in mapped if a<=x['day']<=b]
 override=c.execute('select * from period_overrides where period_id=?',(pid,)).fetchone() if pid else None
 weekdays=override['weekday_override'] if override and override['weekday_override'] is not None else auto
 calculated=max(0,weekdays-len(inside))*8;target=override['target_override'] if override and override['target_override'] is not None else calculated
 work=[dict(x,weekday=datetime.date.fromisoformat(x['day']).weekday()) for x in inside if datetime.date.fromisoformat(x['day']).weekday()<5];weekend=[dict(x,weekday=datetime.date.fromisoformat(x['day']).weekday()) for x in inside if datetime.date.fromisoformat(x['day']).weekday()>=5]
 return {'weekdays':weekdays,'weekday_holidays':len(work),'eligible_weekdays':max(0,weekdays-len(inside)),'target':target,'auto_weekdays':auto,'auto_target':max(0,auto-len(inside))*8,'calculated_target':calculated,'holiday_total':len(inside),'original_holiday_total':len(original),'deduct_holidays':len(inside),'working_holidays':len(work),'weekend_holidays':len(weekend),'weekday_holiday_dates':work,'weekend_holiday_dates':weekend,'deduction_dates':inside,'original_outside_deduction':[x for x in original if not a<=x['observed_day']<=b],'manual_weekdays':bool(override and override['weekday_override'] is not None),'manual_target':bool(override and override['target_override'] is not None)}
def day_total(c,e,d):
 ks={k['name']:k for k in rows(c,'select * from kinds')}
 return sum(ticks(r['value']) for r in effective(c) if r['employee']==e and r['day']==d and ks.get(r['kind'],{}).get('counts'))/HOUR_SCALE

def init(c):
 c.executescript("""CREATE TABLE IF NOT EXISTS employment_intervals(id INTEGER PRIMARY KEY,employee INTEGER NOT NULL,start TEXT NOT NULL,end TEXT NOT NULL DEFAULT '',created_at TEXT,updated_at TEXT,UNIQUE(employee,start));
 CREATE TABLE IF NOT EXISTS holiday_compensations(holiday_day TEXT PRIMARY KEY,observed_day TEXT NOT NULL);
 CREATE TABLE IF NOT EXISTS leave_credit_events(id INTEGER PRIMARY KEY,employee INTEGER NOT NULL,day TEXT NOT NULL,amount REAL NOT NULL,note TEXT,request_key TEXT UNIQUE,payload_hash TEXT,request_mode TEXT,requested_amount REAL,cancelled INTEGER NOT NULL DEFAULT 0,created_at TEXT,cancelled_at TEXT);""")
 v21_init(c)
 c.execute("insert or ignore into settings values('business_date_override','')");c.execute("insert or replace into settings values('business_timezone','Asia/Shanghai')")
 load_business_date(c)
 for e in rows(c,'select * from employees'):
  if not c.execute('select 1 from employment_intervals where employee=?',(e['id'],)).fetchone():c.execute('insert into employment_intervals(employee,start,end,created_at,updated_at) values(?,?,?,?,?)',(e['id'],e['joined'],e['left_on'] or '',audit_now(),audit_now()))
  employment_summary(c,e['id'])
 for g in rows(c,'select * from leave_grants'):
  if not c.execute('select 1 from leave_credit_events where employee=?',(g['employee'],)).fetchone():c.execute('insert into leave_credit_events(employee,day,amount,note,request_key,request_mode,requested_amount,created_at) values(?,?,?,?,?,?,?,?)',(g['employee'],g['day'],g['amount'],'旧唯一增加记录迁移；旧归档不自动恢复。 '+(g['note'] or ''),'migration-'+str(g['employee'])+'-'+str(g['id'])+'-'+g['day'],'migration',g['amount'],audit_now()))
 for e in rows(c,'select id from employees'):
  if c.execute('select 1 from leave_credit_events where employee=?',(e['id'],)).fetchone():credit_summary(c,e['id'])
 sync_period_targets(c);c.commit()

def allocation_recommendations(c,manual_id):
 m=c.execute('select * from manual where id=?',(int(manual_id),)).fetchone()
 if not m:raise ValueError('手工来源不存在')
 if m['day']>=today():raise ValueError('只能分配历史发生的来源')
 remaining=max(0,ticks(m['hours'])-sum(ticks(r[0]) for r in c.execute('select hours from allocations where manual_id=?',(m['id'],))))/HOUR_SCALE
 cap=float(c.execute("select value from settings where key='cap'").fetchone()[0]);target=min(10,cap);start=(datetime.date.fromisoformat(today())-datetime.timedelta(days=15)).isoformat();end=yesterday();who=c.execute('select name from employees where id=?',(m['employee'],)).fetchone()
 result={'manual_id':m['id'],'employee':m['employee'],'name':who['name'] if who else '', 'source_day':m['day'],'remaining':remaining,'window_start':start,'window_end':end,'target':target,'configured_cap':cap,'items':[],'blocked':''}
 k=c.execute("select active,counts from kinds where name='补录工时'").fetchone()
 if not k or not k['active'] or not k['counts']:result['blocked']='请启用补录工时并计入总工时';return result
 if ticks(remaining)<=0:return result
 recorded={r[0] for r in c.execute('select day from records where employee=? union select day from actual_days where employee=? union select day from actual_status where employee=?',(m['employee'],m['employee'],m['employee']))};marked={r[0] for r in c.execute('select day from actual_status where employee=?',(m['employee'],))};hs={r[0] for r in c.execute('select day from holidays')}
 for d in days(start,end):
  if not active(c,m['employee'],d):continue
  total=day_total(c,m['employee'],d);capacity=max(0,ticks(target)-ticks(total))/HOUR_SCALE
  if ticks(capacity)<=0:continue
  result['items'].append({'day':d,'total':total,'capacity':capacity,'suggested':min(capacity,remaining),'registered':d in recorded,'status_marked':d in marked,'triple':d in hs})
 result['items'].sort(key=lambda x:(not x['registered'],-datetime.date.fromisoformat(x['day']).toordinal()));return result

def post(c,path,d):
 import hashlib
 d=dict(d);preserve_hours=False
 if 'hours' in d:
  previous=None
  if path=='/api/manual' and d.get('id'):previous=c.execute('select hours from manual where id=?',(int(d['id']),)).fetchone()
  if path=='/api/schedule' and d.get('employee') and d.get('start')==d.get('end'):previous=c.execute('select hours from schedules where employee=? and day=?',(int(d['employee']),d['start'])).fetchone()
  preserve_hours=bool(previous and same_number(previous[0],d['hours']))
 if 'hours' in d and not preserve_hours:d['hours']=hours_input(d['hours'],1e-9 if path in ['/api/allocate','/api/plan','/api/plan-batch'] else .01 if path=='/api/manual' else 0)
 if path=='/api/save':
  items=[]
  for x in d['items']:
   prior=c.execute('select value from records where employee=? and day=? and kind=?',(int(d['employee']),d['day'],x['kind'])).fetchone()
   value=x['value'] if x['kind']=='备注' or prior and same_number(x['value'],prior[0]) else str(hours_input(x['value'] or 0))
   items.append(dict(x,value=value))
  d['items']=items
 if path=='/api/settings' and 'business_date_override' in d:
  value=d['business_date_override']
  if value:date(value)
  c.execute("insert or replace into settings values('business_date_override',?)",(value,));load_business_date(c);return {'business_date':value or datetime.datetime.now(BIZ_TZ).date().isoformat()}
 if path in ['/api/employment-add','/api/employment-change','/api/employment-delete']:
  e=int(d['employee']);a=d.get('start','');z=d.get('end','');rid=int(d['id']) if d.get('id') else None
  if path=='/api/employment-delete':
   if c.execute('select count(*) from employment_intervals where employee=?',(e,)).fetchone()[0]<=1:raise ValueError('最后一个任职区段不能删除，请使用删除员工')
   if not c.execute('select 1 from employment_intervals where id=? and employee=?',(rid,e)).fetchone():raise ValueError('任职区段不存在')
   c.execute('delete from employment_intervals where id=?',(rid,))
  else:
   interval_check(c,e,a,z,rid)
   if rid:
    if not c.execute('select 1 from employment_intervals where id=? and employee=?',(rid,e)).fetchone():raise ValueError('任职区段不存在')
    c.execute('update employment_intervals set start=?,end=?,updated_at=? where id=?',(a,z,audit_now(),rid))
   else:c.execute('insert into employment_intervals(employee,start,end,created_at,updated_at) values(?,?,?,?,?)',(e,a,z,audit_now(),audit_now()))
  employment_summary(c,e);return {'employee':e}
 if path=='/api/employee-change':
  e=int(d['id']);old=c.execute('select * from employees where id=?',(e,)).fetchone();r=c.execute('select * from employment_intervals where employee=? order by start desc,id desc limit 1',(e,)).fetchone()
  if not old or not r:raise ValueError('员工或任职区段不存在')
  a=d.get('joined',r['start']);z=d.get('left_on','')
  if d['status']=='离职' and not z:raise ValueError('请填写离职日期')
  if d['status']!='离职' and z and z<today():raise ValueError('旧区段已结束，复职请新增区段；若日期误填请显式修正')
  interval_check(c,e,a,z,r['id']);c.execute('update employment_intervals set start=?,end=?,updated_at=? where id=?',(a,z,audit_now(),r['id']));employment_summary(c,e);return {'employee':e,'current_status':c.execute('select status from employees where id=?',(e,)).fetchone()[0]}
 if path=='/api/employee' and not d.get('delete') and not d.get('id'):
  result=v21_post(c,path,d);e=c.execute('select id from employees where name=?',(str(d['name']).strip(),)).fetchone()[0];row=c.execute('select * from employees where id=?',(e,)).fetchone();c.execute('insert into employment_intervals(employee,start,end,created_at,updated_at) values(?,?,?,?,?)',(e,row['joined'],row['left_on'] or '',audit_now(),audit_now()));return result
 if path=='/api/manual':
  if d.get('delete'):return v21_post(c,path,d)
  e=int(d['employee']);day=date(d['day']);historical(day);eligible(c,e,day);amount=float(d['hours']) if preserve_hours else hours_input(d['hours'],.01,24)
  if d.get('id'):
   m=c.execute('select * from manual where id=?',(int(d['id']),)).fetchone()
   if not m:raise ValueError('来源不存在')
   used=sum(ticks(r[0]) for r in c.execute('select hours from allocations where manual_id=?',(m['id'],)))
   if used>ticks(amount):raise ValueError('来源小时不能少于已分配总量')
   if used and m['employee']!=e:raise ValueError('已分配来源不能改员工')
   c.execute('update manual set employee=?,day=?,hours=?,reason=? where id=?',(e,day,amount,str(d['reason']),m['id']))
  else:c.execute('insert into manual(employee,day,hours,reason) values(?,?,?,?)',(e,day,amount,str(d['reason'])))
  return
 if path=='/api/allocate' and not d.get('delete'):
  m=c.execute('select * from manual where id=?',(int(d['manual_id']),)).fetchone()
  if not m:raise ValueError('来源不存在')
  used=sum(ticks(r[0]) for r in c.execute('select hours from allocations where manual_id=?',(m['id'],)))
  if used+ticks(d['hours'])>ticks(m['hours']):raise ValueError('分配超过来源真实剩余工时')
  if d.get('recommended'):
   rec=allocation_recommendations(c,m['id']);item=next((x for x in rec['items'] if x['day']==d['day']),None)
   if not item or ticks(d['hours'])>ticks(item['capacity']):raise ValueError('推荐目标日容量已变化，请重新推荐')
   if d.get('expected_total') is not None and ticks(d['expected_total'])!=ticks(item['total']):raise ValueError('目标日工时已变化，请刷新推荐')
 if path=='/api/grant':
  if d.get('delete'):
   g=c.execute('select * from leave_grants where id=?',(int(d['id']),)).fetchone()
   if not g:return {'operation':'already_deleted'}
   c.execute('update leave_credit_events set cancelled=1,cancelled_at=? where employee=? and cancelled=0',(audit_now(),g['employee']));credit_summary(c,g['employee']);return {'operation':'cleared'}
  e=int(d['employee']);day=date(d['day']);base=c.execute('select * from leave_bases where employee=?',(e,)).fetchone()
  if not base or day<=base['asof']:raise ValueError('增加日期必须严格晚于唯一基准日')
  mode=d.get('mode','append');requested=days_input(d['amount'],.01 if mode=='append' else 0,1000 if mode=='append' else 100000);note=str(d.get('note',''));key=str(d.get('request_key',''))
  if not key or len(key)>120:raise ValueError('增加操作需要唯一请求编号，请刷新后再试')
  payload=hashlib.sha256(json.dumps([e,day,requested,note,mode],ensure_ascii=False).encode()).hexdigest();old=c.execute('select * from leave_credit_events where request_key=?',(key,)).fetchone()
  if old:
   if old['payload_hash']!=payload:raise ValueError('请求编号不能用于不同的增加内容')
   return {'operation':'replayed','cancelled':bool(old['cancelled']),'id':old['id']}
  total=sum(ticks(r[0]) for r in c.execute('select amount from leave_credit_events where employee=? and cancelled=0',(e,)))/HOUR_SCALE
  if d.get('expected_total') is not None and ticks(d['expected_total'])!=ticks(total):raise ValueError('累计增加数已变化，请刷新核对后重新确认')
  if mode=='append':delta=requested
  elif mode=='set_total':
   delta=(ticks(requested)-ticks(total))/HOUR_SCALE
   if delta<0 and sum(ticks(r[0]) for r in c.execute('select amount from leave_credit_events where employee=? and cancelled=0 and day<=?',(e,day)))+ticks(delta)<0:raise ValueError('指定生效日的增加数不足以更正，请处理对应未来事件，不能提前扣成负数')
  else:raise ValueError('增加模式无效')
  c.execute('insert into leave_credit_events(employee,day,amount,note,request_key,payload_hash,request_mode,requested_amount,created_at) values(?,?,?,?,?,?,?,?,?)',(e,day,delta,note,key,payload,mode,requested,audit_now()));total=credit_summary(c,e);return {'operation':'appended' if mode=='append' else 'adjusted','total':total}
 if path=='/api/grant-event-cancel':
  r=c.execute('select * from leave_credit_events where id=?',(int(d['id']),)).fetchone()
  if not r:raise ValueError('增加事件不存在')
  if r['cancelled']:return {'operation':'already_cancelled'}
  c.execute('update leave_credit_events set cancelled=1,cancelled_at=? where id=?',(audit_now(),r['id']));credit_summary(c,r['employee']);return {'operation':'cancelled'}
 if path=='/api/leave':
  e=int(d['employee'])
  if d.get('delete') and c.execute('select 1 from leave_credit_events where employee=? and cancelled=0',(e,)).fetchone():raise ValueError('请先清空增加记录及其有效事件')
  if not d.get('delete') and c.execute('select 1 from leave_credit_events where employee=? and cancelled=0 and day<=?',(e,d['asof'])).fetchone():raise ValueError('新基准不能越过有效增加事件，请先处理增加')
 if path in ['/api/holiday-change','/api/holiday-observed-reset']:
  day=date(d['day'])
  if not c.execute('select 1 from holidays where day=?',(day,)).fetchone():raise ValueError('法定假日不存在')
  if path=='/api/holiday-change':
   label=str(d['label']).strip()
   if not label:raise ValueError('名称不能为空')
   c.execute('update holidays set label=? where day=?',(label,day))
   if d.get('observed_day'):c.execute('insert or replace into holiday_compensations values(?,?)',(day,date(d['observed_day'])))
  else:c.execute('delete from holiday_compensations where holiday_day=?',(day,))
  holiday_map(c);sync_period_targets(c);return
 result=v21_post(c,path,d)
 if path=='/api/holiday':
  if d.get('delete'):c.execute('delete from holiday_compensations where holiday_day=?',(d['day'],))
  holiday_map(c);sync_period_targets(c)
 if path=='/api/employee' and d.get('delete'):
  c.execute('delete from employment_intervals where employee=?',(int(d['id']),));c.execute('delete from leave_credit_events where employee=?',(int(d['id']),))
 return result

def daily_model(c,a,b,allow_long=False):
 result=v21_daily_model(c,a,b,allow_long)
 for row in result:
  for cell in row['days']:
   for key in ['hours','raw_hours','regular','triple','leave']:cell[key]=quantity(cell[key])
   if cell['source']=='历史' and cell['status']!='区间外':
    cap=float(c.execute("select value from settings where key='cap'").fetchone()[0]);ap=c.execute('select * from approvals where employee=? and day=?',(row['employee'],cell['day'])).fetchone()
    if ticks(cell['raw_hours'])>ticks(cap) and not (ap and ticks(ap['total'])==ticks(cell['raw_hours']) and ap['reason']):
     cell.update(included=False,hours=0,regular=0,triple=0,leave=0,warning='超限待人工确认',triple_day=0)
   declared=int(cell['status']=='在岗-值班' and cell['status']!='区间外')
   cell['reported_duty']=declared
   verified=declared and cell['raw_hours']>0 and cell['included'] and (cell['source']=='排班' or cell['status_marked'] and cell['hours_marked'])
   cell['duty']=int(bool(verified));cell['duty_pending']=int(declared and not verified)
 return result

def leave_result(c,e,end,projected):
 result=v21_leave_result(c,e,end,projected)
 if not result['base']:return result
 limit=end if projected else min(end,today());base=result['base'];added=sum(ticks(r[0]) for r in c.execute('select amount from leave_credit_events where employee=? and cancelled=0 and day>? and day<=?',(e,base['asof'],limit)))/HOUR_SCALE
 result['added']=added;result['balance']=quantity(base['opening']+added-(result['used']+result['planned'])/8);return result


def employee_chart_parts(c,rows_data):
 kinds={k['name']:k for k in rows(c,'select * from kinds')};holidays={r['day'] for r in rows(c,'select day from holidays')};actual={}
 for item in effective(c):actual.setdefault((item['employee'],item['day']),[]).append(item)
 def duty_name(day):return '在岗-值班（周六日）' if datetime.date.fromisoformat(day).weekday()>=5 else '在岗-值班（非周六日）'
 def add(target,name,value):target[name]=target.get(name,0)+value
 for employee in rows_data:
  hours={};days_count={};notes=[];missing=0;unconfirmed=0;incomplete=0
  for day in employee['days']:
   d=day['day']
   if d in holidays or day['status']=='区间外':continue
   if day['source']=='历史':
    if day['missing']:state='未登记'
    elif not day['status_marked']:state='状态待标记'
    else:state=day['status']
   else:state=day['status']
   if state=='在岗-值班':state=duty_name(d)
   add(days_count,state,1)
   if state in ['未登记','未排','状态待标记']:missing+=1
   if day['source']=='历史':
    if day['status_marked'] and not day['hours_marked']:incomplete+=1
    if not day['included']:unconfirmed+=1;continue
    for item in actual.get((employee['employee'],d),[]):
     k=kinds.get(item['kind'],{})
     if not k.get('counts'):continue
     amount=ticks(item['value'])
     if amount<=0:continue
     name=item['kind']
     if k.get('work') and not k.get('leave_kind'):name=duty_name(d) if day['status']=='在岗-值班' else '在岗'
     add(hours,name,amount)
   elif day['hours']>0:
    name=duty_name(d) if day['status']=='在岗-值班' else day['status'];add(hours,name,ticks(day['hours']))
  total=sum(hours.values())/HOUR_SCALE
  if missing:notes.append(str(missing)+' 个日期未排/未登记/状态待标记，天数模式可查看')
  if incomplete:notes.append(str(incomplete)+' 个历史日期仅标状态而未维护工时，天数与已核对口径不同')
  if unconfirmed:notes.append(str(unconfirmed)+' 个历史超限待确认日期未计工时占比')
  employee.update(pie_hours=[{'name':k,'value':v/HOUR_SCALE} for k,v in hours.items() if v>0],pie_days=[{'name':k,'value':v} for k,v in days_count.items() if v>0],pie_hours_total=total,pie_days_total=sum(days_count.values()),pie_equivalent_days=total/8,pie_notes='；'.join(notes))
 return rows_data

def statistics(c,a,b,cut=None):
 result=v21_statistics(c,a,b,cut)
 for row in result:
  actual=[d for d in row['days'] if d['source']=='历史'];row['reported_duty']=sum(d['reported_duty'] for d in actual);row['pending_duty']=sum(d['duty_pending'] for d in actual)
  for key in ['actual_regular','actual_triple','projected_regular','projected_triple','leave_used','planned_leave_used']:row[key]=quantity(row[key])
 return employee_chart_parts(c,result)

def state(c):
 for e in rows(c,'select id from employees'):employment_summary(c,e['id'])
 result=v21_state(c)
 for e in rows(c,'select id from employees'):employment_summary(c,e['id'])
 result['employees']=rows(c,'select * from employees');result['employment_intervals']=rows(c,'select * from employment_intervals order by employee,start');result['leave_credit_events']=rows(c,'select * from leave_credit_events order by employee,day,id');result['holidays']=holiday_map(c)
 now=datetime.datetime.now(datetime.timezone.utc);result['server_epoch_ms']=now.timestamp()*1000;result['business_date_override']=BUSINESS_DATE_OVERRIDE;result['business_timezone']='北京时间（东八区）';result['tool_revision']=TOOL_REVISION;result['today']=today();result['yesterday']=yesterday();return result


def annual_actual_usage(c,e,a,z):
 if a>z:return {'hours':0,'today_recorded':False,'unconfirmed_days':0}
 grouped={}
 for r in effective(c):
  if r['employee']==e and a<=r['day']<=z:grouped.setdefault(r['day'],[]).append(r)
 cap=ticks(c.execute("select value from settings where key='cap'").fetchone()[0]);total=0;recorded=False;pending=0
 for day,rs in grouped.items():
  if not active(c,e,day):continue
  hours=ticks(day_total(c,e,day));ap=c.execute('select * from approvals where employee=? and day=?',(e,day)).fetchone()
  if hours>cap and not (ap and ticks(ap['total'])==hours and ap['reason']):pending+=1;continue
  total+=sum(ticks(r['value']) for r in rs if r['kind']=='年假')
  if day==today() and any(r['kind'] not in ['备注','三薪','三薪日'] for r in rs):recorded=True
 return {'hours':total/HOUR_SCALE,'today_recorded':recorded,'unconfirmed_days':pending}
def check_day(c,e,d,confirmed=False,reason=''):
 total=day_total(c,e,d);cap=float(c.execute("select value from settings where key='cap'").fetchone()[0])
 for r in effective(c):
  if r['employee']==e and r['day']==d and r['kind']=='年假' and ticks(r['value'])%ticks(4):raise ValueError('年假必须按4小时递增')
 if ticks(total)>ticks(cap):
  if not confirmed or not str(reason).strip():raise ValueError('当日总工时超过上限，需人工确认合理并填写原因')
  c.execute('insert or replace into approvals values(?,?,?,?,?,?)',(e,d,total,cap,str(reason).strip(),audit_now()))
 else:c.execute('delete from approvals where employee=? and day=?',(e,d))


def validate_database(c,normalized=False):
 tables={r[0] for r in c.execute("select name from sqlite_master where type='table'")}
 allowed={'employees','periods','records','archive','annual','kinds','holidays','schedules','actual_days','manual','allocations','holiday_plan','leave_bases','settings','deleted_kinds','leave_grants','approvals','period_overrides','actual_status','leave_archive','employment_intervals','holiday_compensations','leave_credit_events'}
 if any(t not in allowed and not t.startswith('sqlite_') for t in tables):raise ValueError('备份包含未知数据表，请使用匹配版本的工具备份')
 required={'employees':['id','name'],'periods':['id','label','start','end','target'],'records':['employee','day','kind','value','source'],'annual':['employee','year','opening','grant_days','asof'],'archive':['sheet','content']}
 if c.execute('pragma integrity_check').fetchone()[0]!='ok':raise ValueError('数据库物理完整性检查失败')
 if c.execute("select 1 from sqlite_master where type in ('trigger','view')").fetchone():raise ValueError('备份不得含未知触发器或视图')
 for t,cols in required.items():
  if t not in tables or not set(cols).issubset({r[1] for r in c.execute('pragma table_info('+t+')')}):raise ValueError('备份缺少必要结构：'+t)
 employees={r['id']:r for r in rows(c,'select * from employees')}
 for r in employees.values():
  if type(r['id']) is not int or r['id']<=0:raise ValueError('员工编号必须是正整数')
  if r['name'] is None or not str(r['name']).strip():raise ValueError('员工姓名不能为空')
  if 'joined' in r:date(r['joined'])
  if r.get('left_on'):date(r['left_on']);
  if r.get('left_on') and r['left_on']<r['joined']:raise ValueError('员工入离职顺序无效')
 employee_tables=['records','annual','manual','schedules','actual_days','actual_status','holiday_plan','leave_bases','leave_grants','approvals','employment_intervals','leave_credit_events','leave_archive']
 for t in employee_tables:
  if t not in tables:continue
  for r in rows(c,'select * from '+t):
   if r['employee'] not in employees:raise ValueError(t+'存在无对应员工的记录')
   for key in ['day','asof','start']:
    if key in r and not r[key]:raise ValueError(t+'缺少有效日期')
   if t in ['manual','schedules'] and r['hours'] is None:raise ValueError(t+'小时不能为空')
   if t=='leave_credit_events' and r['cancelled'] not in [0,1]:raise ValueError('年假事件撤回标记无效')
   for key in ['day','asof','start']:
    if key in r and r[key]:date(r[key])
   if t=='employment_intervals' and r.get('end'):date(r['end']);
   for key in ['hours','opening','grant_days','amount','total','cap']:
    if key in r and r[key] is not None:
     x=float(r[key])
     if not math.isfinite(x):raise ValueError(t+'存在非有限数值')
   if t in ['manual','schedules'] and (r['hours']<0 or r['hours']>24):raise ValueError(t+'小时超出允许范围')
 for r in rows(c,'select * from periods'):
  date(r['start']);date(r['end'])
  if r['start']>r['end'] or not math.isfinite(float(r['target'])) or r['target']<0:raise ValueError('周期日期或标准无效')
 if 'holidays' in tables:
  for r in c.execute('select day from holidays'):date(r[0])
 if 'allocations' in tables:
  if 'manual' not in tables:raise ValueError('分配表缺少手工来源表')
  manual={r['id']:r for r in rows(c,'select * from manual')};used={}
  for r in rows(c,'select * from allocations'):
   date(r['day'])
   if r['manual_id'] not in manual or not math.isfinite(float(r['hours'])) or r['hours']<=0:raise ValueError('分配来源关联或小时无效')
   used[r['manual_id']]=used.get(r['manual_id'],0)+ticks(r['hours'])
  if any(v>ticks(manual[k]['hours']) for k,v in used.items()):raise ValueError('来源分配总量超过手工总小时')
 if 'records' in tables:
  for r in rows(c,'select * from records'):
   if r['value'] is None or not r['kind']:raise ValueError('工时属性/值不能为空')
   if r['kind']=='备注':continue
   try:x=float(r['value'])
   except:raise ValueError('数值工时记录不是有效数字')
   if not math.isfinite(x) or x<0 or x>24:raise ValueError('单属性历史工时无效')
 if 'leave_credit_events' in tables and 'leave_grants' in tables:
  for e in employees:
   events=rows(c,'select * from leave_credit_events where employee=?',(e,))
   if not events:continue
   active_events=[r for r in events if not r['cancelled']];summary=c.execute('select * from leave_grants where employee=?',(e,)).fetchone()
   if bool(active_events)!=bool(summary):raise ValueError('年假累计主表与审计事件不一致，请核对备份')
   if summary and (ticks(summary['amount'])!=sum(ticks(r['amount']) for r in active_events) or summary['day']!=max(r['day'] for r in active_events)):raise ValueError('年假累计金额或日期与审计不一致')
 if 'settings' in tables:
  cfg={r['key']:r['value'] for r in rows(c,'select * from settings')}
  if cfg.get('start_date'):date(cfg['start_date'])
  if cfg.get('business_date_override'):date(cfg['business_date_override'])
  if cfg.get('cap'):num(cfg['cap'],1,24)
 if normalized:
  for e in employees:
   intervals=rows(c,'select * from employment_intervals where employee=? order by start',(e,))
   if not intervals:raise ValueError('员工缺少任职区段')
   last=None
   for r in intervals:
    if r['end'] and r['end']<r['start']:raise ValueError('任职结束早于开始')
    if last is not None and r['start']<=(last or '9999-12-31'):raise ValueError('任职区段交叉')
    last=r['end']
   base=c.execute('select * from leave_bases where employee=?',(e,)).fetchone()
   for event in rows(c,'select * from leave_credit_events where employee=? and cancelled=0',(e,)):
    if not base or event['day']<=base['asof']:raise ValueError('有效年假事件不在基准之后')
   credit_validate(c,e)
  holiday_map(c)
  known={r['name'] for r in rows(c,'select * from kinds')}
  for table in ['schedules','actual_status']:
   for r in rows(c,'select * from '+table):
    if r['status'] not in {'在岗','在岗-值班','休'}|known:raise ValueError('排班/实际状态属性关联缺失')
  for r in rows(c,'select * from leave_archive'):
   try:content=json.loads(r['content'])
   except:raise ValueError('年假归档不是有效JSON')
   if not isinstance(content,dict):raise ValueError('年假归档结构无效')
   for key in ['asof','day']:
    if content.get(key):date(content[key])
  hs={r[0] for r in c.execute('select day from holidays')}
  for r in rows(c,'select * from records'):
   if r['kind'] not in known:raise ValueError('工时属性关联缺失')
  for r in rows(c,'select * from holiday_plan'):
   if r['day'] not in hs or not c.execute("select 1 from schedules where employee=? and day=? and status in ('在岗','在岗-值班') and hours>0",(r['employee'],r['day'])).fetchone():raise ValueError('三薪预排与日期或排班不一致')
  for r in rows(c,'select * from holiday_compensations'):
   if r['holiday_day'] not in hs:raise ValueError('补休日来源不存在')
 return True

def restore_database_bytes(body):
 global BUSINESS_DATE_OVERRIDE
 import tempfile
 old=BUSINESS_DATE_OVERRIDE
 with tempfile.TemporaryDirectory(prefix='ledger_restore_',dir=ROOT/'data') as folder:
  candidate=Path(folder)/'candidate.sqlite';candidate.write_bytes(body)
  src=sqlite3.connect(candidate);src.row_factory=sqlite3.Row
  try:
   validate_database(src,False);init(src);validate_database(src,True)
   # All validation and migrations finish before touching live data.
   with con() as dest:
    saved=sqlite3.connect(ROOT/('data/before_restore_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.sqlite'))
    try:dest.backup(saved)
    finally:saved.close()
    src.backup(dest);load_business_date(dest)
  except:
   BUSINESS_DATE_OVERRIDE=old;raise
  finally:src.close()

class H(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def out(self,v,status=200,mime='application/json; charset=utf-8',name=None):
  if not isinstance(v,bytes):v=json.dumps(v,ensure_ascii=False).encode()
  self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(v)));self.send_header('Cache-Control','no-store')
  if name:self.send_header('Content-Disposition','attachment; filename="download'+Path(name).suffix+'"; filename*=UTF-8\'\''+quote(name))
  self.end_headers();self.wfile.write(v)
 def do_GET(self):
  try:
   u=urlparse(self.path);q={k:v[0] for k,v in parse_qs(u.query).items()}
   with con() as c:
    if u.path=='/':return self.out(HTML_BYTES.replace(b'__TOKEN__',TOKEN.encode()),mime='text/html; charset=utf-8')
    if u.path=='/api/state':
     c.execute('BEGIN IMMEDIATE');return self.out(state(c))
    if u.path in ['/api/stats','/api/export']:
     rs=statistics(c,q['start'],q['end']);rs=[r for r in rs if not q.get('employee') or r['employee']==int(q['employee'])]
     if u.path=='/api/stats':return self.out(rs)
     out=io.StringIO();cw=csv.writer(out);keys=[k for k in rs[0] if not k.startswith('pie_') and k not in ['leave_base','projected_leave_base','days','leave_note','projected_leave_note']] if rs else [];labels={'employee': '员工编号', 'name': '姓名', 'actual_regular': '实际普通日工时', 'actual_triple': '实际三薪日工时', 'projected_regular': '预计普通日工时', 'projected_triple': '预计三薪日工时', 'actual_duty': '历史已核对值班天数', 'actual_weekend': '实际周末值班天数', 'projected_duty': '预计值班天数', 'projected_weekend': '预计周末值班天数', 'actual_triple_days': '实际上三薪天数', 'projected_triple_days': '预计上三薪天数', 'missing_schedule': '未来缺排班天数', 'leave_balance': '实际年假余额天', 'projected_leave_balance': '预计年假余额天', 'warning': '提示', 'missing_actual': '历史未登记天数', 'leave_added': '当前生效增加年假天数', 'leave_used': '实际已用年假小时', 'projected_leave_added': '预计截止日前增加年假天数', 'planned_leave_used': '预计排班使用年假小时', 'reported_duty': '历史标记值班天数', 'pending_duty': '历史待核对值班天数'};cw.writerow([labels.get(k,k) for k in keys]);cw.writerows([[r[k] for k in keys] for r in rs]);return self.out(('\ufeff'+out.getvalue()).encode(),mime='text/csv; charset=utf-8',name='团队工时统计表.csv')
    if u.path=='/api/allocation-recommendations':return self.out(allocation_recommendations(c,q['manual_id']))
    if u.path=='/api/history-matrix':return self.out(history_matrix(c,q.get('start'),q.get('end'),q.get('employee')))
    if u.path=='/api/holiday-timeline':return self.out(holiday_timeline(c,q['start'],q['end']))
    if u.path=='/api/timeline':return self.out(daily_model(c,q['start'],q['end']))
    if u.path=='/api/backup':
     return self.out(database_backup_bytes(c),mime='application/octet-stream',name='团队工时数据库备份.sqlite')
    if u.path=='/api/archive':return self.out(rows(c,'select * from archive'))
   self.out({'error':'未找到'},404)
  except Exception as e:self.out({'error':str(e)},400)
 def do_POST(self):
  try:
   if self.headers.get('X-Token')!=TOKEN:return self.out({'error':'请刷新页面'},403)
   n=int(self.headers.get('Content-Length',0))
   if n>50000000:raise ValueError('文件过大')
   b=self.rfile.read(n);path=urlparse(self.path).path
   if path=='/api/restore':
    restore_database_bytes(b);return self.out({'ok':True})
   with con() as c:
    c.execute('BEGIN IMMEDIATE');result=post(c,path,json.loads(b))
   self.out({'ok':True}|(result if isinstance(result,dict) else {}))
  except Exception as e:self.out({'error':str(e)},400)


class SingleInstance:
 def __init__(self):self.file=None;self.acquired=False;self.existing='';self.revision=None
 def acquire(self):
  import os,json
  DB.parent.mkdir(parents=True,exist_ok=True);fd=os.open(DB.parent/'service.lock',os.O_RDWR|os.O_CREAT,0o600);self.file=os.fdopen(fd,'r+b')
  if os.fstat(fd).st_size==0:
   try:self.file.write(b'\0');self.file.flush()
   except OSError:pass
  self.file.seek(0)
  try:
   if os.name=='nt':
    import msvcrt;msvcrt.locking(self.file.fileno(),msvcrt.LK_NBLCK,1)
   else:
    import fcntl;fcntl.flock(self.file.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
   self.acquired=True;self.publish('');return True
  except (OSError,IOError):
   self.file.seek(1)
   try:info=json.loads(self.file.read().decode());url=info.get('url','');self.revision=info.get('revision');self.existing=url if __import__('re').fullmatch(r'http://127\.0\.0\.1:\d{1,5}',url) else ''
   except:self.existing=''
   self.file.close();self.file=None;return False
 def publish(self,url):
  import os,json
  self.file.seek(1);self.file.write(json.dumps({'pid':os.getpid(),'url':url,'database':str(DB.resolve()),'revision':TOOL_REVISION}).encode());self.file.truncate();self.file.flush()
 def close(self):
  if not self.file:return
  import os
  try:
   if self.acquired:
    self.publish('');self.file.seek(0)
    if os.name=='nt':
     import msvcrt;msvcrt.locking(self.file.fileno(),msvcrt.LK_UNLCK,1)
    else:
     import fcntl;fcntl.flock(self.file.fileno(),fcntl.LOCK_UN)
  finally:self.file.close();self.file=None


_raw_get=H.do_GET
_raw_post=H.do_POST
def _dated_get(self):
 global REQUEST_DAY
 old=REQUEST_DAY;REQUEST_DAY=today()
 try:return _raw_get(self)
 finally:REQUEST_DAY=old
def _dated_post(self):
 global REQUEST_DAY
 old=REQUEST_DAY;REQUEST_DAY=today()
 try:return _raw_post(self)
 finally:REQUEST_DAY=old
H.do_GET=_dated_get;H.do_POST=_dated_post
_raw_end_headers=H.end_headers
def _safe_headers(self):
 self.send_header('Content-Security-Policy',"default-src 'self' data: blob:; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; font-src 'self' data:; connect-src 'self'; img-src 'self' data: blob:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
 self.send_header('X-Content-Type-Options','nosniff');return _raw_end_headers(self)
H.end_headers=_safe_headers


def verify_embedded_assets():
 import re,hashlib
 chart=re.search(br'<script>(.*?)</script>',HTML_BYTES,re.S)
 if not chart or hashlib.sha256(chart.group(1)).hexdigest()!=OFFLINE_CHART_HASH:raise ValueError('内嵌图表资源校验失败，请重新获取完整脚本')
 if not SEED_BYTES.startswith(b'SQLite format 3\0'):raise ValueError('初始数据库资源无效')

def prepare_database():
 DB.parent.mkdir(parents=True,exist_ok=True)
 if not DB.exists():
  # Exclusive creation: never truncate or overwrite an existing user database.
  try:
   with DB.open('xb') as f:f.write(SEED_BYTES)
  except FileExistsError:pass

def main():
 verify_embedded_assets()
 lock=SingleInstance()
 if not lock.acquire():
  print('同一数据目录已有实例，未启动第二个服务。')
  if lock.existing:
   if lock.revision!=TOOL_REVISION:raise ValueError('已有服务版本不同，请先关闭旧服务再启动新脚本')
   webbrowser.open(lock.existing)
  else:print('已有实例正在启动或关闭，请稍候。')
  return
 try:
  prepare_database()
  access_init()
  with con() as c:validate_database(c,False);init(c);validate_database(c,True)
  server=HTTPServer(('127.0.0.1',0),H);url='http://127.0.0.1:'+str(server.server_port);lock.publish(url)
  print('掌柜点卯簿：'+url+'\n业务日期采用北京时间；请保持本窗口运行。')
  timer=threading.Timer(.8,lambda:webbrowser.open(url));timer.daemon=True;timer.start()
  try:server.serve_forever()
  except KeyboardInterrupt:pass
  finally:server.server_close()
 finally:lock.close()


# v30: local authentication, RBAC and append-only application audit (2026-12-21).
# Credentials and audit are deliberately separate from business backup/restore.
import hashlib,hmac,time,os
AUTH_DB=DB.parent/'team_access.sqlite'
AUTH_SESSIONS={}
AUTH_FAILURES={}
AUTH_TTL=8*3600

def access_db():
 c=sqlite3.connect(AUTH_DB,timeout=20);c.row_factory=sqlite3.Row;return c

def password_hash(password,salt=None):
 salt=salt or secrets.token_hex(16)
 return salt,hashlib.pbkdf2_hmac('sha256',password.encode('utf-8'),bytes.fromhex(salt),600000).hex()

def access_init():
 initial_password=None
 AUTH_DB.parent.mkdir(parents=True,exist_ok=True)
 with access_db() as c:
  c.execute('BEGIN IMMEDIATE')
  c.execute("create table if not exists users(id integer primary key autoincrement,username text not null unique,role text not null check(role in ('admin','editor')),enabled integer not null default 1,salt text not null,digest text not null,created_at text not null)")
  c.execute("create table if not exists edit_audit(id integer primary key,at text not null,username text not null,action text not null,details text not null)")
  schema=c.execute("select sql from sqlite_master where type='table' and name='users'").fetchone()[0]
  legacy=list(c.execute("select id,username,role,enabled,created_at from users where role='reader'"))
  if 'reader' in schema or legacy:
   max_id=c.execute('select coalesce(max(id),0) from users').fetchone()[0]
   for r in legacy:
    access_audit(c,'系统升级','移除阅读账户授权',{'previous':dict(r),'reason':'人人无需登录即可阅读；移除此冗余账户，不提升其编辑权限，保留业务数据与原日志'})
   c.execute("create table users_v30(id integer primary key autoincrement,username text not null unique,role text not null check(role in ('admin','editor')),enabled integer not null default 1,salt text not null,digest text not null,created_at text not null)")
   c.execute("insert into users_v30(id,username,role,enabled,salt,digest,created_at) select id,username,role,enabled,salt,digest,created_at from users where role in ('admin','editor')")
   c.execute('drop table users');c.execute('alter table users_v30 rename to users')
   if c.execute("select 1 from sqlite_sequence where name='users'").fetchone():c.execute("update sqlite_sequence set seq=max(seq,?) where name='users'",(max_id,))
   else:c.execute("insert into sqlite_sequence(name,seq) values('users',?)",(max_id,))
  if not c.execute('select 1 from users limit 1').fetchone():
   username=os.environ.get('TEAM_ADMIN_USERNAME','admin').strip() or 'admin'
   if len(username)>80:raise ValueError('初始管理员用户名不能超过80个字符')
   initial_password=os.environ.get('TEAM_ADMIN_PASSWORD','')
   generated=not initial_password
   if generated:initial_password=secrets.token_urlsafe(18)
   if not 10<=len(initial_password)<=256:raise ValueError('TEAM_ADMIN_PASSWORD长度须为10～256个字符')
   salt,digest=password_hash(initial_password)
   c.execute('insert into users(username,role,salt,digest,created_at) values(?,?,?,?,?)',(username,'admin',salt,digest,audit_now()))
   if not generated:initial_password=None
 try:AUTH_DB.chmod(0o600)
 except OSError:pass
 if initial_password is not None:
  print('首次启动已创建超级用户 '+username+'；临时初始密码：'+initial_password+'\n此密码仅显示一次，登录后请立即修改。',flush=True)

def access_audit(c,user,action,details,table='edit_audit'):
 c.execute('insert into '+table+'(at,username,action,details) values(?,?,?,?)',(audit_now(),user,action,json.dumps(details,ensure_ascii=False,default=str)))

def access_user(handler,admin=False):
 session=AUTH_SESSIONS.get(handler.headers.get('X-Session',''))
 if not session or session['expires']<time.time():return None
 with access_db() as c:r=c.execute('select id,username,role,enabled from users where id=?',(session['id'],)).fetchone()
 if not r or not r['enabled'] or r['role'] not in ('admin','editor') or (admin and r['role']!='admin'):return None
 return dict(r)

def business_snapshot(c):
 result={}
 for row in c.execute("select name from main.sqlite_master where type='table' and name not like 'sqlite_%' order by name"):
  name=row[0];quoted='"'+name.replace('"','""')+'"'
  result[name]=[dict(x) for x in c.execute('select * from main.'+quoted)]
 return result

def business_changes(before,after):
 from collections import Counter
 changed={}
 for table in before.keys()|after.keys():
  a=Counter(json.dumps(r,ensure_ascii=False,sort_keys=True,default=str) for r in before.get(table,[]))
  b=Counter(json.dumps(r,ensure_ascii=False,sort_keys=True,default=str) for r in after.get(table,[]))
  if a!=b:changed[table]={'before_removed':[json.loads(x) for x,n in (a-b).items() for _ in range(n)],'after_added':[json.loads(x) for x,n in (b-a).items() for _ in range(n)]}
 return changed

_access_original_get=H.do_GET

def access_get(self):
 path=urlparse(self.path).path
 try:
  if path=='/api/access/me':
   user=access_user(self);return self.out({'user':user,'mode':'edit' if user and user['role'] in ('admin','editor') else 'read'})
  if path in ('/api/access/users','/api/access/audit'):
   if not access_user(self,True):return self.out({'error':'仅超级用户可以管理用户及查看编辑日志'},403)
   with access_db() as c:
    if path.endswith('/users'):return self.out(rows(c,'select id,username,role,enabled,created_at from users order by id'))
    q={k:v[0] for k,v in parse_qs(urlparse(self.path).query).items()};page=max(1,int(q.get('page','1')));search=q.get('search','').strip()
    where=" where username like ? or action like ?" if search else '';args=('%'+search+'%','%'+search+'%') if search else ()
    total=c.execute('select count(*) from edit_audit'+where,args).fetchone()[0]
    return self.out({'total':total,'page':page,'items':rows(c,'select * from edit_audit'+where+' order by id desc limit 50 offset ?',args+((page-1)*50,))})
  return _access_original_get(self)
 except Exception as e:return self.out({'error':str(e)},400)

def access_post(self):
 global REQUEST_DAY
 old=REQUEST_DAY;REQUEST_DAY=today()
 try:
  if self.headers.get('X-Token')!=TOKEN:return self.out({'error':'页面验证失效，请刷新'},403)
  origin=self.headers.get('Origin')
  if origin and origin!='http://'+self.headers.get('Host',''):return self.out({'error':'禁止跨站写入'},403)
  path=urlparse(self.path).path
  user=access_user(self)
  if path not in ('/api/access/login','/api/access/logout') and (not user or user['role'] not in ('admin','editor')):
   return self.out({'error':'当前为阅读模式。请使用有编辑权限的账户登录后再操作'},403)
  n=int(self.headers.get('Content-Length',0))
  if n<0 or n>50000000:raise ValueError('文件过大')
  body=self.rfile.read(n)
  if path.startswith('/api/access/'):
   d=json.loads(body or b'{}')
   if path=='/api/access/login':
    name=str(d.get('username','')).strip();password=str(d.get('password',''));now=time.time();key=(self.client_address[0],name)
    if len(name)>80 or len(password)>256:return self.out({'error':'用户名或密码错误'},401)
    failures,until=AUTH_FAILURES.get(key,(0,0))
    if until>now:return self.out({'error':'尝试次数过多，请15分钟后重试'},429)
    with access_db() as c:
     r=c.execute('select * from users where username=?',(name,)).fetchone()
     salt=r['salt'] if r else '00'*16;digest=password_hash(password,salt)[1]
     if not r or not r['enabled'] or not hmac.compare_digest(digest,r['digest']):
      failures+=1;AUTH_FAILURES[key]=(failures,now+900 if failures>=5 else 0);access_audit(c,name,'登录失败',{'reason':'用户名、密码或启用状态无效'})
      return self.out({'error':'用户名或密码错误，或账户已停用'},401)
     AUTH_FAILURES.pop(key,None)
     if r['role'] not in ('admin','editor'):
      access_audit(c,name,'编辑登录被拒绝',{'role':'reader'});return self.out({'error':'此账户只有阅读权限，不能切换至编辑模式'},403)
     session=secrets.token_urlsafe(32);AUTH_SESSIONS[session]={'id':r['id'],'expires':now+AUTH_TTL}
     for k in list(AUTH_SESSIONS):
      if AUTH_SESSIONS[k]['expires']<now:AUTH_SESSIONS.pop(k,None)
     access_audit(c,name,'登录编辑模式',{})
     return self.out({'ok':True,'session':session,'user':{k:r[k] for k in ('id','username','role')}})
   if path=='/api/access/logout':
    AUTH_SESSIONS.pop(self.headers.get('X-Session',''),None)
    if user:
     with access_db() as c:access_audit(c,user['username'],'退出编辑模式',{})
    return self.out({'ok':True})
   if not user or user['role']!='admin':return self.out({'error':'仅超级用户可以管理账户'},403)
   if path=='/api/access/user-delete':
    uid=int(d.get('id') or 0)
    if uid<=0 or d.get('confirmed') is not True:raise ValueError('请明确确认删除指定账户')
    with access_db() as c:
     c.execute('BEGIN IMMEDIATE')
     r=c.execute('select id,username,role,enabled,created_at from users where id=?',(uid,)).fetchone()
     if not r:raise ValueError('用户不存在或已被删除')
     if r['role']=='admin' and r['enabled'] and c.execute("select count(*) from users where role='admin' and enabled=1").fetchone()[0]<=1:raise ValueError('不能删除最后一位启用的超级用户')
     if uid==user['id']:raise ValueError('不能删除当前登录账户，请使用另一位超级用户登录后操作')
     c.execute('delete from users where id=?',(uid,))
     access_audit(c,user['username'],'删除用户',{'previous':dict(r),'business_data_preserved':True,'existing_audit_preserved':True})
    for k in list(AUTH_SESSIONS):
     if AUTH_SESSIONS[k]['id']==uid:AUTH_SESSIONS.pop(k,None)
    return self.out({'ok':True})
   if path=='/api/access/user':
    with access_db() as c:
     c.execute('BEGIN IMMEDIATE');uid=int(d.get('id') or 0);r=c.execute('select * from users where id=?',(uid,)).fetchone() if uid else None
     if uid and not r:raise ValueError('用户不存在')
     name=str(d.get('username','')).strip();role=d.get('role');enabled=1 if d.get('enabled',True) else 0
     if not name or len(name)>80 or role not in ('admin','editor'):raise ValueError('用户名或权限无效')
     if r and r['role']=='admin' and r['enabled'] and (role!='admin' or not enabled) and c.execute("select count(*) from users where role='admin' and enabled=1").fetchone()[0]<=1:raise ValueError('必须保留至少一位启用的超级用户')
     password=str(d.get('password',''))
     if (not r or password) and (len(password)<10 or len(password)>256):raise ValueError('密码必须为10～256个字符')
     if r:
      c.execute('update users set username=?,role=?,enabled=? where id=?',(name,role,enabled,uid))
      if password:
       salt,digest=password_hash(password);c.execute('update users set salt=?,digest=? where id=?',(salt,digest,uid))
     else:
      salt,digest=password_hash(password);uid=c.execute('insert into users(username,role,enabled,salt,digest,created_at) values(?,?,?,?,?,?)',(name,role,enabled,salt,digest,audit_now())).lastrowid
     access_audit(c,user['username'],'修改用户' if r else '新增用户',{'id':uid,'username':name,'role':role,'enabled':enabled,'password_changed':bool(password),'previous':{k:r[k] for k in ('username','role','enabled')} if r else None})
    for k in list(AUTH_SESSIONS):
     if AUTH_SESSIONS[k]['id']==uid:AUTH_SESSIONS.pop(k,None)
    return self.out({'ok':True})
   return self.out({'error':'未找到'},404)
  if path=='/api/restore':
   with con() as c:before=business_snapshot(c)
   restore_database_bytes(body)
   with con() as c:changes=business_changes(before,business_snapshot(c))
   with access_db() as c:access_audit(c,user['username'],path,{'changes':changes})
   return self.out({'ok':True})
  with con() as c:
   c.execute('attach database ? as access_log',(str(AUTH_DB),));c.execute('BEGIN IMMEDIATE')
   before=business_snapshot(c);result=post(c,path,json.loads(body));changes=business_changes(before,business_snapshot(c))
   access_audit(c,user['username'],path,{'changes':changes},'access_log.edit_audit')
  return self.out({'ok':True}|(result if isinstance(result,dict) else {}))
 except Exception as e:return self.out({'error':str(e)},400)
 finally:REQUEST_DAY=old

H.do_GET=access_get
H.do_POST=access_post

if __name__=='__main__':
 try:main()
 except Exception as exc:
  import traceback
  traceback.print_exc()
  hint='启动失败：'+str(exc)+'\n请确认Python版本>=3.10、脚本文件夹可写，以及数据库未损坏。已有数据库不会自动覆盖。'
  print(hint)
  try:
   import tkinter as tk
   from tkinter import messagebox
   root=tk.Tk();root.withdraw();messagebox.showerror('团队工时工具',hint);root.destroy()
  except Exception:pass
  try:input('按回车退出…')
  except (EOFError,RuntimeError):pass
