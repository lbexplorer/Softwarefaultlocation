#!/usr/bin/env python3
"""
格式化并分类 OpenStack 日志。

功能：
- 将原始 OpenStack 日志行解析为标准字段：时间戳、主机名、PID、日志级别、日志消息
- 将 `round_1` 归类为故障日志（fault），`round_2` 归类为正常日志（normal）
- 在 `data/formatted/` 下生成按子系统/测试组织的输出（每个原始文件的 `.formatted` 文件与每轮的合并 `combined.formatted.log`）

用法示例：
	python src/formatData.py --data-dir "../data"

退出策略：尽量容错（忽略无法解码的字节），对无法匹配的行附加到上一个日志条目。
"""
import argparse
import os
import re
import socket
from datetime import datetime


TIMESTAMP_RE = re.compile(r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}(?:\.\d+)?)\s+(?P<pid>\d+)\s+(?P<level>[A-Z]+)\s+(?P<rest>.*)$")


def ensure_dir(path):
	os.makedirs(path, exist_ok=True)


def format_entry(timestamp, hostname, pid, level, message):
	# 标准化时间戳为 ISO 8601（保留毫秒如果存在）
	try:
		if '.' in timestamp:
			dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S.%f")
			ts = dt.isoformat(sep='T')
		else:
			dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
			ts = dt.isoformat(sep='T')
	except Exception:
		ts = timestamp
	# 输出字段：时间戳 主机名 PID 日志级别 日志消息（以 tab 分隔）
	return f"{ts}\t{hostname}\t{pid}\t{level}\t{message}\n"


def process_log_file(in_path, out_path, hostname):
	entries = []
	prev = None
	try:
		with open(in_path, 'r', encoding='utf-8', errors='replace') as f:
			for raw in f:
				line = raw.rstrip('\n')
				m = TIMESTAMP_RE.match(line)
				if m:
					# 如果已有未写入的 prev，保存它
					if prev is not None:
						entries.append(prev)
					timestamp = m.group('timestamp')
					pid = m.group('pid')
					level = m.group('level')
					rest = m.group('rest')
					prev = (timestamp, hostname, pid, level, rest)
				else:
					# 非匹配行：把它当作上一条消息的延续
					if prev is None:
						# 没有上下文，则当作没有时间戳的行，使用空 pid/level
						prev = ('', hostname, '', '', line)
					else:
						# 把这行追加到上一条消息
						ts, hn, pid, lvl, msg = prev
						prev = (ts, hn, pid, lvl, msg + '\n' + line)
		if prev is not None:
			entries.append(prev)
	except Exception:
		# 读取失败则创建一个单行输出，保留文件名
		entries = [("", hostname, "", "", f"<UNREADABLE> {in_path}")]

	ensure_dir(os.path.dirname(out_path))
	with open(out_path, 'w', encoding='utf-8') as out:
		for ts, hn, pid, lvl, msg in entries:
			if ts:
				out.write(format_entry(ts, hn, pid, lvl, msg))
			else:
				# 无时间戳的保底格式
				out.write(f"\t{hn}\t{pid}\t{lvl}\t{msg}\n")


def walk_and_format(data_dir, out_base):
	hostname = socket.gethostname()
	# 支持两种传入方式：
	# 1) data_dir 为数据根目录，包含子系统目录（Nova/Cinder/Neutron）
	# 2) data_dir 为某个子系统目录（例如 .../data/Cinder），直接包含 Test_* 目录
	entries = sorted(os.listdir(data_dir))
	# 判断 data_dir 是否为子系统目录（包含 Test_ 开头的目录）
	is_subsystem_dir = any(name.startswith('Test_') and os.path.isdir(os.path.join(data_dir, name)) for name in entries)
	if is_subsystem_dir:
		subsystems = [os.path.basename(os.path.normpath(data_dir))]
		subsystem_paths = [data_dir]
	else:
		subsystems = [name for name in entries if os.path.isdir(os.path.join(data_dir, name))]
		subsystem_paths = [os.path.join(data_dir, name) for name in subsystems]

	# 遍历每个子系统目录（Nova/Cinder/Neutron 或直接传入的子系统）
	for subsystem, subpath in zip(subsystems, subsystem_paths):
		if not os.path.isdir(subpath):
			continue
		# 遍历每个 Test_* 测试目录
		for test in sorted(os.listdir(subpath)):
			testpath = os.path.join(subpath, test)
			if not os.path.isdir(testpath):
				continue
			logs_dir = os.path.join(testpath, 'logs')
			if not os.path.isdir(logs_dir):
				continue
			for round_name in ('round_1', 'round_2'):
				round_dir = os.path.join(logs_dir, round_name)
				if not os.path.isdir(round_dir):
					continue
				label = 'fault' if round_name == 'round_1' else 'normal'
				# 输出目录： out_base/label/subsystem/test/round_name/...
				target_round_dir = os.path.join(out_base, label, subsystem, test, round_name)
				ensure_dir(target_round_dir)

				# 遍历 round 目录，处理所有文件，保留子目录结构
				for root, _, files in os.walk(round_dir):
					rel_root = os.path.relpath(root, round_dir)
					for fname in files:
						in_file = os.path.join(root, fname)
						# 构造输出文件路径
						out_rel_dir = os.path.join(target_round_dir, rel_root)
						ensure_dir(out_rel_dir)
						out_file = os.path.join(out_rel_dir, fname + '.formatted')
						process_log_file(in_file, out_file, hostname)

				# 为该测试该 round 生成合并文件（按文件顺序合并）
				combined_path = os.path.join(out_base, label, subsystem, test, f'{round_name}.combined.formatted.log')
				with open(combined_path, 'w', encoding='utf-8') as combined:
					# 按文件路径排序，逐个写入
					for root, _, files in os.walk(os.path.join(out_base, label, subsystem, test, round_name)):
						for fname in sorted(files):
							if not fname.endswith('.formatted'):
								continue
							fpath = os.path.join(root, fname)
							with open(fpath, 'r', encoding='utf-8', errors='replace') as r:
								for l in r:
									combined.write(l)


def main():
	parser = argparse.ArgumentParser(description='Format and classify OpenStack experiment logs')
	default_data = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
	parser.add_argument('--data-dir', default=default_data, help='Path to `data/` folder')
	parser.add_argument('--out-dir', default=None, help='Output base dir (default: data/formatted)')
	args = parser.parse_args()

	data_dir = args.data_dir
	if not os.path.isabs(data_dir):
		data_dir = os.path.abspath(data_dir)
	out_base = args.out_dir or os.path.join(data_dir, 'formatted')
	ensure_dir(out_base)

	print(f'Processing data dir: {data_dir}')
	walk_and_format(data_dir, out_base)
	print(f'Finished. Formatted logs are under: {out_base}')


if __name__ == '__main__':
	main()
