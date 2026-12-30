import pexpect

router = pexpect.spawn("ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null cisco@192.168.56.101",
                       encoding="utf-8", timeout=120)
router.expect("assword: ")
router.sendline("cisco123!")
for command in ("configure terminal", "no ip http secure-server", "no ip http authentication", "no restconf",
                "end", "show running-config | include ip http|restconf", "exit"):
    router.expect("#")
    router.sendline(command)
router.expect(pexpect.EOF)
print(router.before)
