security_rules = """
port=22, access=open
port=80, access=open
port=3389, access=restricted
encryption=enabled
password=123456
"""

def check_ssh_open(rules):
    if "port=22, access=open" in rules:
            print("警告：SSH端口22对外敞开")

            def check_weak_password(rules):
                if "password=123456" in rules:
                        print("警告：密码太弱")

                        def check_rdp_exposed(rules):
                            if "port=3389" in rules:
                                    print("警告：远程桌面端口3389存在")

                                    check_ssh_open(security_rules)
                                    check_weak_password(security_rules)
                                    check_rdp_exposed(security_rules)# 追踪所有修改文件
                                    git add .
                                    # 填写本次更新备注
                                    git commit -m "完成安全检查脚本开发"
                                    