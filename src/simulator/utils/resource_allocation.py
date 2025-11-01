def allocate_resources(disaster_data, available_resources):
    # Example logic for allocating resources based on disaster data
    allocation = {}
    
    # Sort disaster data by severity
    sorted_disasters = sorted(disaster_data, key=lambda x: x['severity'], reverse=True)
    
    for disaster in sorted_disasters:
        if available_resources <= 0:
            break
        
        # Allocate resources based on the severity of the disaster
        needed_resources = disaster['required_resources']
        allocated = min(needed_resources, available_resources)
        
        allocation[disaster['id']] = allocated
        available_resources -= allocated
    
    return allocation

def calculate_resource_needs(disaster_data):
    # Calculate total resource needs based on disaster data
    total_needs = sum(disaster['required_resources'] for disaster in disaster_data)
    return total_needs

def assess_resource_distribution(allocation, total_needs):
    # Assess how well resources are distributed
    total_allocated = sum(allocation.values())
    efficiency = total_allocated / total_needs if total_needs > 0 else 0
    return efficiency