class SwissMCPServer:

    def get_official_source(self, intent):

        data = {
            "work_permit": {
                "authority": "State Secretariat for Migration (SEM)",
                "website": "https://www.sem.admin.ch/"
            },
            "registration": {
                "authority": "Swiss Government",
                "website": "https://www.ch.ch/en/"
            },
            "health_insurance": {
                "authority": "Federal Office of Public Health",
                "website": "https://www.bag.admin.ch/"
            },
            "general": {
                "authority": "Swiss Government",
                "website": "https://www.ch.ch/en/"
            }
        }

        return data[intent]