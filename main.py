import xml.etree.ElementTree as ET
import json
import argparse
import os

def build_xml_element(key, value):
    """
    Recursively builds XML elements from nested Python structures.
    """
    if isinstance(value, dict):
        elem = ET.Element(key)
        for k, v in value.items():
            child = build_xml_element(k, v)
            elem.append(child)
        return elem

    elif isinstance(value, list):
        container = ET.Element(key)
        for item in value:
            item_elem = build_xml_element("item", item)
            container.append(item_elem)
        return container

    else:
        elem = ET.Element(key)
        elem.text = str(value)
        return elem

def generate_xml(filename, root_tag, data):
    """
    Generate an XML file from nested dictionary/list data.
    
    :param filename: Output XML file name.
    :param root_tag: The root XML tag.
    :param data: Dictionary of data.
    """
    root = build_xml_element(root_tag, data)
    tree = ET.ElementTree(root)
    tree.write(filename, encoding='utf-8', xml_declaration=True)



def main():
    parser = argparse.ArgumentParser(description="Convert a JSON file to XML.")
    parser.add_argument('--input', '-i', required=True, help='Path to the input JSON file')
    parser.add_argument('--output', '-o', required=True, help='Path to the output XML file')
    parser.add_argument('--root', '-r', required=True, help='Root tag for the XML file')

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' does not exist.")
        return

    with open(args.input, 'r', encoding='utf-8') as f:
        data = json.load(f)

    generate_xml(args.output, args.root, data)
    print(f"XML file was generated: {args.output}")



if __name__ == "__main__":
    main()
