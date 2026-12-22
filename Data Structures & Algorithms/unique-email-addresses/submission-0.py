class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique = set()

        for e in emails:
            local, domain = e.split('@')
            local = local.split('+')[0] #split local by + and take only the first part
            local = local.replace(".", "")
            unique.add((local, domain))
            print(unique)

        print("final: ", unique)
        return len(unique)