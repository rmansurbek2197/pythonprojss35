import argparse

parser = argparse.ArgumentParser(description='Murakkab commandlar')
subparsers = parser.add_subparsers(dest='command')

create_parser = subparsers.add_parser('create')
create_parser.add_argument('-n', '--name', required=True)
create_parser.add_argument('-a', '--age', type=int, required=True)

delete_parser = subparsers.add_parser('delete')
delete_parser.add_argument('-n', '--name', required=True)

list_parser = subparsers.add_parser('list')

update_parser = subparsers.add_parser('update')
update_parser.add_argument('-n', '--name', required=True)
update_parser.add_argument('-a', '--age', type=int)

args = parser.parse_args()
if args.command == 'create':
    print(f'Create: {args.name}, {args.age} yoshda')
elif args.command == 'delete':
    print(f'Delete: {args.name}')
elif args.command == 'list':
    print('List')
elif args.command == 'update':
    print(f'Update: {args.name}, {args.age} yoshda')