import db_helpers as db

def add_sample_data():
    print("Adding sample service providers...")
    
    # Get service IDs
    services = db.get_approved_services()
    service_map = {s['name']: s['id'] for s in services}
    
    # Sample providers
    sample_providers = [
        # Electricians
        {'service': 'Electrician', 'name': 'John Smith', 'phone': '+919876543210', 'country': 'India', 'state': 'Maharashtra', 'city': 'Mumbai'},
        {'service': 'Electrician', 'name': 'Raj Kumar', 'phone': '+919876543211', 'country': 'India', 'state': 'Maharashtra', 'city': 'Mumbai'},
        {'service': 'Electrician', 'name': 'Mike Johnson', 'phone': '+919876543212', 'country': 'India', 'state': 'Karnataka', 'city': 'Bangalore'},
        
        # Plumbers
        {'service': 'Plumber', 'name': 'David Lee', 'phone': '+919876543213', 'country': 'India', 'state': 'Maharashtra', 'city': 'Mumbai'},
        {'service': 'Plumber', 'name': 'Amit Patel', 'phone': '+919876543214', 'country': 'India', 'state': 'Gujarat', 'city': 'Ahmedabad'},
        
        # Carpenters
        {'service': 'Carpenter', 'name': 'Robert Brown', 'phone': '+919876543215', 'country': 'India', 'state': 'Maharashtra', 'city': 'Pune'},
        {'service': 'Carpenter', 'name': 'Suresh Reddy', 'phone': '+919876543216', 'country': 'India', 'state': 'Telangana', 'city': 'Hyderabad'},
        
        # Painters
        {'service': 'Painter', 'name': 'Chris Wilson', 'phone': '+919876543217', 'country': 'India', 'state': 'Maharashtra', 'city': 'Mumbai'},
        {'service': 'Painter', 'name': 'Vijay Singh', 'phone': '+919876543218', 'country': 'India', 'state': 'Delhi', 'city': 'New Delhi'},
        
        # Mechanics
        {'service': 'Mechanic', 'name': 'Tom Anderson', 'phone': '+919876543219', 'country': 'India', 'state': 'Karnataka', 'city': 'Bangalore'},
        {'service': 'Mechanic', 'name': 'Ravi Sharma', 'phone': '+919876543220', 'country': 'India', 'state': 'Maharashtra', 'city': 'Mumbai'},
    ]
    
    for provider in sample_providers:
        if provider['service'] in service_map:
            db.add_provider(
                service_map[provider['service']],
                provider['name'],
                provider['phone'],
                provider['country'],
                provider['state'],
                provider['city']
            )
            print(f"Added: {provider['name']} - {provider['service']} in {provider['city']}")
    
    print("\n✅ Sample data added successfully!")
    print("You can now test the bot with these providers.")

if __name__ == '__main__':
    add_sample_data()
