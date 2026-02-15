def calculate_fic_index(drug_a_concentration, drug_b_concentration, combined_concentration):
    """
    Calculate the Fractional Inhibitory Concentration (FIC) index for two drugs.
    """
    fic_a = drug_a_concentration / combined_concentration
    fic_b = drug_b_concentration / combined_concentration
    return fic_a + fic_b


def calculate_bliss_synergy_score(observed_effect, expected_effect):
    """
    Calculate the Bliss synergy score for drug combinations.
    """
    return observed_effect - expected_effect


def calculate_loewe_additivity(drug_a_effect, drug_b_effect):
    """
    Calculate the Loewe additivity score for drug combinations.
    """
    return drug_a_effect + drug_b_effect


def synergy_analysis(drug_a_data, drug_b_data):
    """
    Perform comprehensive synergy analysis between two drugs based on combination models.
    """
    results = {}
    results['FIC Index'] = calculate_fic_index(drug_a_data['concentration'], drug_b_data['concentration'], drug_a_data['combined_concentration'])
    results['Bliss Synergy Score'] = calculate_bliss_synergy_score(drug_a_data['observed_effect'], drug_b_data['expected_effect'])
    results['Loewe Additivity'] = calculate_loewe_additivity(drug_a_data['effect'], drug_b_data['effect'])
    
    return results

# Example usage:
# drug_a = {'concentration': 0.5, 'combined_concentration': 1.0, 'observed_effect': 70, 'expected_effect': 60}
# drug_b = {'concentration': 0.5, 'effect': 40}
# analysis_results = synergy_analysis(drug_a, drug_b)
# print(analysis_results)