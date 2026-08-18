def find_authority(location):

    location = location.lower()

    if "lucknow" in location:
        return {
            "department": "Lucknow Nagar Nigam",
            "email": "complaint@lmc.up.gov.in"
        }

    if "delhi" in location:
        return {
            "department": "Municipal Corporation of Delhi",
            "email": "complaints@mcd.nic.in"
        }

    return {
        "department": "Municipal Corporation",
        "email": "support@city.gov"
    }