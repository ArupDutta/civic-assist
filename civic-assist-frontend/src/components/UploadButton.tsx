interface Props {
    onSelect: (file: File) => void;
    disabled?: boolean;
}

function UploadButton({
    onSelect,
    disabled
}: Props) {

    function handleChange(
        event: React.ChangeEvent<HTMLInputElement>
    ) {

        const file = event.target.files?.[0];

        if (file)
            onSelect(file);

    }

    return (

        <label
            className="flex h-11 w-11 cursor-pointer items-center justify-center rounded-full border border-slate-300 bg-white transition hover:bg-slate-100"
        >

            📷

            <input
                hidden
                type="file"
                accept="image/*"
                disabled={disabled}
                onChange={handleChange}
            />

        </label>

    );

}

export default UploadButton;